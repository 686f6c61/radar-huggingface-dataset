# Rahspide/MNN-Pocket-0.3B-RU-Chat-GGUF

## Resumen

MNN-Pocket-0.3B-RU-Chat-GGUF es la distribucion en formato GGUF del modelo Rahspide/MNN-Pocket-0.3B-RU-Chat, un asistente conversacional en ruso de tan solo 302.830.976 parametros (0,3 B) desarrollado por Rahspide. El modelo parte de una base preentrenada (Rahspide/MNN-Pocket-0.3B-RU) sobre la que se aplico un ajuste supervisado (SFT) de 12,2 millones de tokens en su version v2.0 (reconstruida el 25 de noviembre de 2026). Su proposito es ofrecer un asistente de instrucciones en ruso que quepa en dispositivos con recursos muy limitados, incluidos telefonos moviles.

La relevancia de esta publicacion reside en su tamano: con builds desde 208 MB (Q4_1) hasta 580 MB (F16), es viable ejecutarlo en CPU o en hardware de gama baja, algo poco habitual en asistentes conversacionales con plantilla de chat propia. La licencia Apache 2.0 facilita su integracion en productos comerciales.

El repositorio incluye cuatro cuantizaciones GGUF (F16, Q8_0, Q4_K_M y Q4_1), plantilla ChatML propia y mediciones de rendimiento con llama-bench sobre CPU x86 de 16 hilos y sobre servidores de 4 vCPU. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks de calidad es limitada; los datos que faltan se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MNN-Pocket-0.3B-RU; no se detalla en la informacion proporcionada) |
| Parametros totales | 302.830.976 (0,3 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q4_1 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal en safetensors segun metadatos) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base MNN-Pocket-0.3B-RU (tipo de transformer, atencion, normalizacion, etc.). Lo que si se documenta es el proceso de ajuste: la version v2.0 de los pesos se reconstruyo el 25 de noviembre de 2026 con una receta revisada y 12,2 millones de tokens de SFT sobre el modelo preentrenado Rahspide/MNN-Pocket-0.3B-RU. No se indica si hubo RLHF, DPO u otras fases de alineacion posteriores al SFT, ni la composicion del dataset de instrucciones.

El modelo emplea una plantilla de chat ChatML propia, lo que exige usar la opcion `--jinja` en llama.cpp para que el modelo responda en lugar de continuar el prompt. Las builds v1 siguen disponibles en la rama `v1` del repositorio principal. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ruso, con soporte secundario de ingles.
- Seguimiento de instrucciones (instruction-following) gracias al SFT de 12,2 M de tokens.
- Conversacion multi-turno mediante plantilla ChatML.
- Ejecucion en CPU y en dispositivos de bajos recursos por su tamano reducido.
- Despliegue via llama.cpp y ecosistema GGUF (compatible con endpoints, segun tags del repo).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en ruso para aplicaciones moviles: con el build Q4_K_M (223 MB) o Q4_1 (208 MB) el modelo cabe en un telefono y responde con 84-85 tok/s de generacion en CPU de 16 hilos, suficiente para chat interactivo.
- Prototipado rapido de chatbots en ruso: el despliegue con `llama-cli -hf ... --jinja` permite tener un asistente funcional en minutos sin GPU.
- Educacion y demostraciones: responder preguntas basicas (por ejemplo, "que es la inflacion") en entornos con hardware minimo, como aulas o portatiles antiguos.
- Pruebas de integracion en pipelines de CI: el build Q8_0 (309 MB, casi sin perdida) sirve como referencia para validar plantillas y formato de salida antes de desplegar modelos mayores.
- Servicios de bajo coste en servidores de 4 vCPU: con 47-52 tok/s de generacion, puede atender peticiones ligeras en infraestructura economica.
- Filtrado o clasificacion ligera de texto en ruso: respuestas cortas y deterministas con plantilla controlada, utiles para tareas de etiquetado simple.
- Base para fine-tuning adicional: al ser Apache 2.0 y de 0,3 B, es un punto de partida barato para experimentar con SFT en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia con llama-bench (9 repeticiones, prompt 512, generacion 128, CPU x86 de 16 hilos, Ryzen 7 7735HS):

| Build | Procesamiento de prompt | Generacion |
|---|---|---|
| Q4_K_M | 608 ± 78 tok/s | 84 ± 27 tok/s |
| Q4_1 | 451 ± 39 tok/s | 85 ± 28 tok/s |
| Q8_0 | 816 ± 84 tok/s | 59 ± 20 tok/s |

En un servidor de 4 vCPU los mismos builds alcanzan 47-52 tok/s de generacion. El autor advierte que el host estaba compartido y que las cifras pueden variar hasta un tercio entre ejecuciones; los logs crudos estan en `review/llama_bench.log` del repositorio principal.

## Requisitos de hardware

- VRAM/RAM estimada: entre 208 MB (Q4_1) y 580 MB (F16) solo para los pesos; con overhead de contexto, reservar al menos 0,5-1 GB de RAM.
- GPU recomendadas: no se documentan; el modelo esta optimizado para CPU. Cualquier GPU consumer reciente (RTX 3060 o superior) puede ejecutarlo sobradamente via llama.cpp con offload.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en CPU sin GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), ecosistema GGUF compatible (Ollama, LM Studio, etc.); requiere `--jinja` para la plantilla ChatML.
- Latencia y throughput: 84-85 tok/s de generacion en CPU x86 de 16 hilos (Q4_K_M/Q4_1), 59 tok/s con Q8_0; 47-52 tok/s en servidor de 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-RU-Chat-GGUF | 0,3 B | no disponible | Apache 2.0 | GGUF en HF | Asistente en ruso, optimizado para CPU |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 K | Apache 2.0 | safetensors, GGUF | Multilingue, ampliamente soportado |
| SmolLM2-360M-Instruct | 0,36 B | 8 K | Apache 2.0 | safetensors, GGUF | Ingles principalmente, muy ligero |

Las cifras de contexto y rendimiento de los modelos comparables no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria. No hay datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Tamano muy reducido (0,3 B): capacidad de razonamiento, conocimiento factual y coherencia limitadas; esperable mayor tasa de alucinacion que en modelos de varios miles de millones de parametros.
- Idiomas: el modelo esta orientado al ruso; el soporte de ingles es secundario y no se documenta su calidad.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar conversaciones largas con garantias.
- Plantilla obligatoria: sin `--jinja` (o sin aplicar la plantilla ChatML correcta) el modelo continua el prompt en lugar de responder.
- Sin datos de benchmarks de calidad ni de evaluacion de sesgos; no hay evidencia publicada sobre su comportamiento en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia de los datos de SFT antes de usos sensibles.
- Las cifras de rendimiento provienen de hosts compartidos y pueden degradarse hasta un tercio segun la carga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat-GGUF
- Modelo principal: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat
- Modelo base preentrenado: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU
- Rama v1 de builds anteriores: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat/tree/v1
- Log de llama-bench: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat/blob/main/review/llama_bench.log
