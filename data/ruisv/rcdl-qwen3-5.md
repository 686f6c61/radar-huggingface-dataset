# ruisv/rcdl-qwen3.5

## Resumen
RCDL Qwen3.5 es una conversion lista para usar de Qwen3.5-0.8B y Qwen3.5-2B para la NPU de Rockchip RK3588 y RK3588S. El paquete lo publica el autor ruisv, y su rasgo diferencial es que evita el paso habitual de compilacion: las capas lineales ya estan en int8 con escala por canal de salida, los pesos estan en safetensors con el layout del motor RCDL y el modelo carga directamente en el stack de RCDL, sin transformers ni librknnrt. La arquitectura de partida es un hibrido de la familia Qwen3.5 que combina capas Gated DeltaNet (recurrencias lineales) y capas de atencion con compuerta; la variante de 2B es el doble de ancha que la de 0.8B. El paquete esta pensado para dispositivos edge con capacidad de computo muy limitada: en un RK3588S con la NPU a 1 GHz, el modelo de 0.8B genera hasta 38,2 tokens/s con decodificacion especulativa y el de 2B ronda los 20,4 tokens/s, con perdida de perplejidad inferior al 0,35% frente al modelo original en float32. El de 0.8B incluye codificador visual (float16 sobre NPU) y soporta entrada de imagen y texto, mientras que el de 2B, por ahora, es solo texto. Resulta relevante porque ofrece una alternativa propia a rkllm en hardware Rockchip: el 0.8B supera a rkllm 1.3.1 en velocidad (38,2 frente a 23,4 tokens/s) y en calidad (perplejidad +0,23% frente a +2,94%, MMLU 43,2% frente a 39,0%).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Gated DeltaNet + capas de atencion con compuerta; codificador visual (solo 0.8B) |
| Parametros totales | Dos variantes: 0,8B y 2B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8 (int8 por canal de salida con activaciones cuantizadas por token); normas y recurrencias en float32; codificador visual en float16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout del motor RCDL); vision_576.rnpu (float16); tokenizer.json / tokenizer_config.json; draft_vocab.txt para la decodificacion especulativa |

## Arquitectura y entrenamiento
El modelo base Qwen3.5 combina capas Gated DeltaNet —una recurrencia lineal que reduce el coste de atencion en secuencias largas— con capas de atencion con compuerta. La variante de 2B duplica el ancho de la de 0.8B. En esta conversion de RCDL, todas las capas lineales se despegan hacia la NPU del RK3588 en int8 con escala por canal de salida; las recurrencias, las capas de atencion y las normalizaciones permanecen en la CPU en float32. La generacion usa una capa de prediccion multi-token propia del modelo: redacta un segundo token en cada paso, que el modelo verifica, de modo que las respuestas ganan velocidad sin cambiar su salida.

Los datos de entrenamiento originales de Qwen3.5 no se detallan en la informacion disponible (no se indica numero de tokens, composicion del dataset ni uso de RLHF/DPO). La conversion respeta el tokenizador original sin modificarlo y aporta `draft_vocab.txt` con los 65536 tokens que puntua la etapa de borrador. La variante de 0.8B incluye, ademas, el codificador visual del checkpoint en float16 sobre NPU, a 576 parches de 16x16 pixeles, mas una tabla de posiciones aprendida y frecuencias rotatorias reescaladas por tamano de imagen en CPU. La variante de 2B no incluye codificador visual: compilado en float16 no alcanza aun la precision de la de 0.8B.

## Capacidades
- Generacion de texto en chino e ingles.
- Modo de razonamiento (thinking) y tool calling / function calling.
- Comprension de imagenes en la variante de 0.8B (respeta la relacion de aspecto de la imagen).
- Capacidades de agente y razonamiento multi-paso (declaradas en la model card; orientado sobre todo a la variante de 2B).
- Decodificacion especulativa integrada con la capa de prediccion multi-token del modelo.
- Inferencia en NPU de Rockchip RK3588 / RK3588S via RCDL (sin transformers ni rknn-toolkit2).

## Casos de uso
- Atencion al cliente en dispositivo local: el 0.8B mantiene conversaciones multi-turno y puede leer imagenes (por ejemplo, fotos de averias) con un codificador visual que tarda unos 277 ms por imagen en la NPU, lo que permite responder en local sin enviar datos a la nube.
- Agentes de herramientas en el propio dispositivo: el 2B obtiene 75,0% en BFCL v3 (1240 preguntas) y elige la funcion correcta entre 100 opciones 71 de 100 veces, suficiente para asistentes de domotica o control de sistemas locales que invocan APIs concretas.
- Asistente de accesibilidad en vision: chips con solo RK3588S pueden ejecutar el 0.8B a ~38 tokens/s para describir imagenes a personas con discapacidad visual, sin conexion a internet.
- Punto de venta o terminal de campo: con 0.95 GB de descarga para el 0.8B y 1.96 GB para el 2B, cabe en almacenamiento de una placa Rockchip y permite transcripcion de formularios o clasificacion de consultas en texto y herramienta.
- Clasificacion y extraccion de datos estructurados en ingesta de documentos: el tool calling del 2B (78,0% en llamadas simples, 85,5% en multiples) permite convertir enunciados en llamadas JSON tipadas integrables en pipelines locales.
- Chat offline en oficina o aula: el 0.8B alcanza 540 tokens/s de preprocesado de prompt con 512 tokens, por lo que es viable como asistente de consulta sobre textos propios almacenados en el dispositivo.
- Prototipado rapido de aplicaciones VLM en edge: el paquete ya viene compilado y admite reiniciar la conversacion en RCDL sin recompilar nada, sirve para validar ideas de imagen+texto antes de pasar a hardware mayor.

## Benchmarks y rendimiento
Resultados medidos por el autor en RK3588S (kernel BSP 6.1.118, driver NPU 0.9.8, NPU 1 GHz, gobernador CPU en rendimiento):

| Metrica | Qwen3.5-0.8B (RCDL) | Qwen3.5-2B (RCDL) | Referencia |
|---|---:|---:|---|
| Velocidad de respuesta, especulativa (por defecto) | 38,2 tok/s (35,6 con gobernador por defecto) | 20,4 tok/s (17,0 con gobernador por defecto) | rkllm 1.3.1 con 0.8B: 23,4 tok/s |
| Velocidad de respuesta, token a token | 28,6 tok/s | 14,0 tok/s | — |
| Velocidad de prompt (512 tokens) | 540 tok/s | 360 tok/s | — |
| Imagen | 277 ms en NPU y ~25 ms en CPU | no incluida | — |
| Perplejidad WikiText-2 frente a float32 | +0,23% (15,263 vs 15,228); acuerdo siguiente token 97,6% | +0,31% (10,665 vs 10,633); 97,8% | rkllm 1.3.1: +2,94% |
| MMLU (500 preguntas, 0-shot) | 43,2% (float32: 43,4%) | 57,6% (float32: 57,8%) | rkllm: 39,0% |
| C-Eval (500 preguntas, 0-shot) | 51,4% (float32: 51,6%) | 61,0% (float32: 61,0%) | rkllm: 47,6% |
| BFCL v3 (1240 preguntas) | 63,8% (float32: 64,7%) | 75,0% (float32: 74,3%) | — |
| Elegir la funcion correcta entre 100 (14 858 tokens) | 63/100 (float32: 58) | 71/100 (float32: 75) | — |
| Codificador visual frente a float32 | coseno medio 0,9995-0,9997 en 5 fotos de 4 formas | no aplica | — |

Desglose de BFCL v3:
| Tarea | 0.8B | 0.8B float32 | 2B | 2B float32 |
|---|---:|---:|---:|---:|
| simple (400) | 68,0% | 72,5% | 78,0% | 76,5% |
| multiple (200) | 69,0% | 70,0% | 85,5% | 86,5% |
| parallel (200) | 38,0% | 41,5% | 52,5% | 52,0% |
| parallel multiple (200) | 56,5% | 55,5% | 75,5% | 74,5% |
| irrelevance (240) | 80,0% | 74,2% | 79,6% | 78,8% |
| total (1240) | 63,8% | 64,7% | 75,0% | 74,3% |

## Requisitos de hardware
- Destino: Rockchip RK3588 o RK3588S; ambos producen los mismos tokens y perplejidad al ultimo bit.
- Descarga en disco: 0,95 GB (directorio `qwen3.5-0.8b-w8/`) y 1,96 GB (`qwen3.5-2b-w8/`). El archivo de pesos ocupa 741,1 MB en el 0.8B y 1857,5 MB en el 2B.
- No se especifican requisitos de VRAM, porque la inferencia se reparte entre la NPU del SoC (capas lineales en int8, y codificador visual en float16 para el 0.8B) y la CPU (recurrencias, atencion y normas en float32).
- El codificador visual de 0.8B necesita 197,9 MB en NPU mas 6,8 MB para la tabla de posiciones y frecuencias rotatorias.
- Stack: RCDL 0.10.0 o superior (las versiones previas fallan con tokenizers 1.0). El motor accede directamente al driver rknpu; no requiere librknnrt, rkllm ni rknn-toolkit2.
- Servidor HTTP: `rcdl.llm.serve` alimenta las herramientas en la primera peticion (~49 s en el 2B) y sirve las siguientes desde la cache (media de 6,8 s).
- GPU recomendadas, latencia en consumer GPU y despliegue en vLLM/llama.cpp/Ollama/TGI: no disponibles; el paquete es especifico del chip Rockchip y de RCDL.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (medido en RK3588S) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| RCDL Qwen3.5-0.8B (w8) | 0,8B | no disponible | 38,2 tok/s; MMLU 43,2%; C-Eval 51,4%; perplejidad +0,23%; BFCL 63,8% | apache-2.0 | HF: ruisv/rcdl-qwen3.5 |
| RCDL Qwen3.5-2B (w8) | 2B | no disponible | 20,4 tok/s; MMLU 57,6%; C-Eval 61,0%; perplejidad +0,31%; BFCL 75,0% | apache-2.0 | HF: ruisv/rcdl-qwen3.5 |
| rkllm 1.3.1 (W8A8) con 0.8B | 0,8B | no disponible | 23,4 tok/s; MMLU 39,0%; C-Eval 47,6%; perplejidad +2,94% | no especificada para rkllm | stack de Rockchip |
| Qwen/Qwen3.5-0.8B (original float32) | 0,8B | no disponible | MMLU 43,4%; C-Eval 51,6%; BFCL 64,7%; referencia de perplejidad 15,228 | apache-2.0 | HF, revision 2fc06364 |
| Qwen/Qwen3.5-2B (original float32) | 2B | no disponible | MMLU 57,8%; C-Eval 61,0%; BFCL 74,3%; referencia de perplejidad 10,633 | apache-2.0 | HF, revision 15852e8c |

## Limitaciones y advertencias
- Idiomas: solo chino e ingles; no se documenta soporte de castellan u otros idiomas.
- Contexto: la longitud de contexto maxima no se indica en la informacion disponible, asi que conviene validarla contra el modelo original antes de producir.
- Codificador visual: la variante de 2B no lo incluye, por lo que no puede procesar imagenes actualmente; el de 0.8B trabaja con 576 parches de 16x16 y su reescalado de posiciones en CPU.
- Precision: las perdidas frente a float32 son pequenas pero existen (perplejidad +0,23% y +0,31%; BFCL cae 0,9 puntos en el 0.8B y mejora 0,7 en el 2B). En produccion conviene comprobar con un conjunto propio.
- Tool calling: la tarea en paralelo del 0.8B cae a 38,0% y el 2B a 52,5%; para agentes con llamadas paralelas intensivas el 2B es la opcion razonable.
- El modelo esta pensado para NPU Rockchip con RCDL; fuera de ese stack no sirve sin reconversión. Con tokenizers 1.0 y versiones de RCDL anteriores a 0.10.0 falla la generacion de texto.
- Contexto de seguridad: como otros LLM, puede alucinar hechos y llamadas a herramientas; el paquete no incluye filtros de contenido ni documentacion de sesgos de Qwen3.5.
- Licencia apache-2.0 en el modelo base y en la conversion: el uso comercial esta permitido con las obligaciones habituales (conservar avisos y atribucion). No se detalla licencia del stack RCDL.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha; la validacion de terceros es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/ruisv/rcdl-qwen3.5
- RCDL (repo principal): https://github.com/ruisv/rcdl
- Documentacion del stack NPU abierto: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Guia de modelos de lenguaje en RCDL: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md
- Qwen3.5-0.8B (base): https://huggingface.co/Qwen/Qwen3.5-0.8B (revision 2fc06364)
- Qwen3.5-2B (base): https://huggingface.co/Qwen/Qwen3.5-2B (revision 15852e8c)
