# sraivante/superfast-tiny-home-robotics-json-1m-v3

## Resumen

Superfast Tiny Home Robotics JSON 1M v3 es un modelo de lenguaje de 1.143.328 parámetros entrenado desde cero por el autor independiente sraivante. Su única función es convertir una instrucción en inglés o hinglish (mezcla de hindi e inglés) en un único comando JSON de dispositivo para domótica y robótica doméstica, incluyendo reglas condicionales del tipo "si la temperatura supera 42 grados, apaga el calentador". No es un modelo de propósito general: es un parser determinista entre el reconocimiento de voz y el actuador.

La relevancia del modelo está en su extrema ligereza y en su runtime. Los pesos ocupan 2,1 MB en fp16 y la inferencia se ejecuta únicamente con numpy, sin PyTorch, sin librería de tokenizador, sin GPU y sin conexión a internet. Está pensado para dispositivos de borde como una Raspberry Pi 5 que simultáneamente hace detección de palabra de activación. Frente a la v1 de la serie (30 comandos, 10 tipos de dispositivo, runtime de transformers), la v3 cubre 1.004 dispositivos, 12 acciones y 7 métricas de sensor para reglas.

La arquitectura es un decoder causal de estilo GPT con vocabulario a nivel de carácter de 78 símbolos, dimensión 160, 4 capas, 4 cabezas, FFN de 512 y contexto de 360 caracteres. El modelo se publica bajo licencia Apache-2.0 y los datos de entrenamiento son sintéticos y generados por plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo GPT, a nivel de caracter |
| Parametros totales | 1.143.328 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 360 caracteres |
| Tipos de cuantizacion | fp16 (pesos publicados en `model/model_v3_fp16.npz`, 2.146.783 bytes) |
| Idiomas soportados | Inglés (en) e hinglish/hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | NPZ de numpy (no safetensors, no GGUF) |
| Vocabulario | 78 símbolos a nivel de carácter |
| Dimension del modelo | d=160, 4 capas, 4 cabezas, FFN 512 |
| Dependencias de runtime | numpy (y flask opcional para el servidor) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de estilo GPT con atención multi-cabeza estándar, entrenado desde cero y operando a nivel de carácter sobre un vocabulario de 78 símbolos. La configuración es d=160, 4 capas, 4 cabezas de atención, FFN de 512 y una ventana de contexto de 360 caracteres, suficiente para una instrucción corta más la regla condicional asociada. Al ser a nivel de carácter, no requiere tokenizador externo: el texto de entrada se mapea directamente a índices del vocabulario.

El entrenamiento se realizó sobre el dataset sintético y generado por plantillas `sraivante/home-commands-json-v3`, que cubre 1.004 dispositivos, 12 acciones y 7 métricas de sensor para reglas condicionales. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; dado que la tarea es una conversión determinista instrucción-a-JSON, lo habitual en este tipo de modelos es un entrenamiento supervisado puro. La innovación técnica destacable no está en la arquitectura sino en el despliegue: motor de inferencia en numpy puro, pesos de 2,1 MB y ejecución en CPU sin dependencias de deep learning.

## Capacidades

- Conversión de instrucciones en inglés o hinglish a un único comando JSON de dispositivo, con campos `activity`, `subject` y `action`.
- Generación de reglas condicionales con el campo `when`, que incluye `metric`, `op` y `value` (por ejemplo, temperatura mayor que 42, humedad del suelo menor que 20, hora igual a 19:00).
- Cobertura de 1.004 dispositivos, 12 acciones y 7 métricas de sensor según la model card.
- Comprensión de expresiones coloquiales en hinglish ("bhai bedroom ka pankha high pe chala do", "roz shaam 7 baje garden ki batti chala do").
- Ejecución offline y en CPU, sin GPU ni conexión a internet.
- Salida estructurada y restringida a un esquema JSON fijo, lo que facilita su validación determinista posterior.
- No soporta tool calling genérico, ni razonamiento multi-paso, ni visión, ni audio, ni modo de pensamiento. Su ámbito es exclusivamente el parseo de comandos domésticos.

## Casos de uso

- Parseo de voz a comando en un asistente doméstico local: el modelo se sitúa entre el reconocimiento de voz y el actuador, convirtiendo la transcripción en JSON en decenas o cientos de milisegundos en una Raspberry Pi 5, sin depender de la nube.
- Automatización de reglas condicionales en domótica: el modelo genera el campo `when` con métrica, operador y umbral, que un motor de reglas determinista evalúa contra las lecturas de sensores (temperatura, humedad del suelo, hora).
- Control de dispositivos en un robot doméstico de bajo coste: al ejecutarse con numpy y 2,1 MB de pesos, cabe en el mismo SoC que gestiona la detección de palabra de activación sin competir por GPU.
- Despliegue en entornos sin conectividad: instalaciones rurales, sótanos o viviendas con red aislada donde no se puede invocar un LLM remoto.
- Interfaz multilingüe para usuarios que hablan hinglish: el modelo acepta frases mezcladas de hindi e inglés, algo que los modelos generalistas suelen resolver con menor consistencia en dominios muy acotados.
- Componente de bajo coste en pipelines de pruebas: al ser determinista y ligero, se puede ejecutar en CI para validar el esquema JSON de un conjunto de comandos sin aprovisionar GPU.
- Servidor HTTP local opcional: la model card menciona un servidor flask y una imagen Docker, útiles para integrar el parser en un panel de control doméstico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Exact match (todas) | home-commands-json-v3, 1.500 filas reservadas, decodificación greedy | 96,73 |
| Exact match (comandos simples, n=900) | home-commands-json-v3 | 96,89 |
| Exact match (reglas condicionales, n=600) | home-commands-json-v3 | 96,50 |

Rendimiento medido en Raspberry Pi 5 Model B, 16 GB RAM, Debian 13.2/aarch64, Python 3.13.5 (lote 1, 20 calentamientos y 500 llamadas cronometradas):

| Hilos | Mediana ms | p95 ms | p99 ms | Peticiones/s en serie | RSS del proceso MiB | Temperatura CPU °C (min-media-max) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 410,38 | 553,20 | 558,65 | 2,53 | 43,77 | 59,0-60,9-63,4 |
| 4 | 393,10 | 550,26 | 553,48 | 2,55 | 44,67 | 60,0-62,0-64,5 |

Latencia en escritorio (Intel Core i7-1360P, Python 3.13, numpy 2.3, hilos por defecto): 70-90 ms para un comando simple de unos 30 caracteres y 130-150 ms para una regla condicional de unos 70 caracteres. RSS del proceso con el motor cargado y caliente: 73 MB. La latencia está dominada por la sobrecarga de Python por carácter generado, no por los FLOPs.

Comprobación de calidad en dispositivo: 192/200 sobre un diagnóstico del conjunto de entrenamiento, que el autor aclara explícitamente que no es precisión sobre datos reservados.

## Requisitos de hardware

- VRAM: no requiere GPU. Los pesos ocupan 2,1 MB en fp16 y el proceso completo ronda 44 MB de RSS en Raspberry Pi 5 y 73 MB en escritorio.
- GPU recomendadas: ninguna. El modelo está diseñado para CPU.
- Cabe en cualquier GPU de consumo, pero no la necesita; también cabe en microcontroladores y SBC de gama baja.
- CPU de referencia medida: Raspberry Pi 5 Model B (16 GB), con mediana de 393-410 ms por petición y unas 2,5 peticiones por segundo en serie.
- Opciones de despliegue: motor propio en numpy incluido en el repositorio, servidor opcional con flask e imagen Docker. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no están en safetensors ni GGUF y el modelo no usa el stack de transformers.
- Latencia y throughput: 70-90 ms por comando simple y 130-150 ms por regla condicional en un i7-1360P; 393-410 ms de mediana en Raspberry Pi 5 con 2,53-2,55 peticiones por segundo en serie.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Runtime |
|---|---|---|---|---|---|
| superfast-tiny-home-robotics-json-1m-v3 | 1,14 M | 360 caracteres | Texto a JSON doméstico, a nivel de carácter | Apache-2.0 | numpy puro |
| superfast-tiny-home-robotics-json-1m-v1 | No disponible | No disponible | 30 comandos, 10 tipos de dispositivo | Apache-2.0 | transformers |
| LLM generalista pequeño (por ejemplo, de 1-3 B) | 1.000-3.000 M | Miles de tokens | Propósito general, incluido JSON | Variable | PyTorch, llama.cpp, vLLM |

La diferencia clave frente a un LLM generalista no es la calidad absoluta sino el coste: dos órdenes de magnitud menos parámetros, ejecución sin GPU y un esquema de salida acotado que reduce el espacio de error.

## Limitaciones y advertencias

- Ámbito muy restringido: solo genera comandos JSON domésticos dentro del esquema y el vocabulario de dispositivos del dataset de entrenamiento. Cualquier otra tarea queda fuera de su alcance.
- Riesgo de alucinación estructural: puede producir JSON sintácticamente válido pero con un dispositivo, acción o métrica inexistente o incorrecta, especialmente ante entradas fuera de distribución o con ruido de transcripción de voz.
- La cobertura de idiomas se limita a inglés y hinglish/hindi; no se documenta soporte de castellano ni de otras lenguas.
- El contexto de 360 caracteres limita las instrucciones a frases cortas; no admite conversaciones multi-turno ni contexto acumulado.
- Los resultados de exact match (96,73 %) son declarados por el autor y no han sido verificados de forma independiente; además, el autor aclara que la comprobación en Raspberry Pi (192/200) es un diagnóstico sobre el conjunto de entrenamiento, no precisión reservada.
- El entrenamiento con datos sintéticos y plantillas puede no generalizar a formulaciones reales de usuarios, acentos o errores de reconocimiento de voz.
- No debe usarse como componente de seguridad o control directo de actuadores: la model card recomienda mantener la seguridad, los permisos y el estado de los dispositivos en código determinista bajo control del integrador.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el comportamiento del modelo en producción.
- No es compatible con los runners estándar (vLLM, llama.cpp, Ollama, TGI), lo que obliga a usar el motor numpy del repositorio o a portar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/superfast-tiny-home-robotics-json-1m-v3
- Version anterior v1: https://huggingface.co/sraivante/superfast-tiny-home-robotics-json-1m-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sraivante/home-commands-json-v3
- Datos de evaluación versionados: https://huggingface.co/datasets/sraivante/home-commands-json-v3/tree/edge-rpi5-20260926.1/edge_benchmarks/rpi5-2026-09-26
- Informe de metodología en Raspberry Pi 5: `edge_benchmarks/rpi5-2026-09-26/REPORT.md` (dentro del repositorio del modelo)
- Lecturas de latencia y temperatura: `edge_benchmarks/rpi5-2026-09-26/readings.csv` (dentro del repositorio del modelo)
- Mediciones en bruto: `edge_benchmarks/rpi5-2026-09-26/results` (dentro del repositorio del modelo)
