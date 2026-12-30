# Xylolabs/LFM3-Omni-2B-tt-model

## Resumen

LFM3-Omni-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo LiquidAI/LFM3-Omni-2B sobre un acelerador Tenstorrent Blackhole P150 mediante el runtime `tensix-runner`, los núcleos `tensix-kernels` y `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero, sino un empaquetado de inferencia: los pesos se cargan desde el repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix en formato `bfp8/` con un tamaño de 2,10 GB y el commit `54eba3b24986`.

El modelo base, LFM3-Omni-2B, procede de LiquidAI y pertenece a la familia LFM3 (modelos fundacionales de tipo Liquid). La ficha del paquete no detalla la arquitectura interna ni los datos de entrenamiento más allá de la referencia al modelo base, por lo que los apartados de arquitectura y capacidades se limitan a lo documentado: generación de texto y soporte de *tool calling* (el propio README incluye una comprobación `tt-model check --tools`).

Su relevancia es de nicho pero concreta: ofrece una vía reproducible para servir un modelo de 2B con cuantización `bfp8` en hardware Tenstorrent, con una medición de rendimiento publicada (61,0 ms de TTFT y 87,21 tok/s de generación en un chip P150) y un changelog activo (última actualización de 2026-12-29). Es una alternativa comunitaria, no afiliada a Tenstorrent, para entornos de borde con Blackhole y Linux x86_64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete remite al modelo base LiquidAI/LFM3-Omni-2B, familia LFM3) |
| Parametros totales | 2B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | `max_model_len = 4224` configurado en el servidor del bundle |
| Tipos de cuantizacion | `bfp8` (los pesos del repositorio auxiliar ocupan 2,10 GB) |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (pesos); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | Artefacto `bfp8/` en safetensors según repositorio auxiliar Tenstorrent-Tensix; el repositorio principal es un bundle de despliegue |

## Arquitectura y entrenamiento

La ficha del repositorio no aporta información sobre la arquitectura interna del modelo base (no se especifica si es transformer, híbrido o de espacio de estado), ni sobre el número de tokens de entrenamiento, composición del dataset o si se aplicaron técnicas de ajuste como RLHF o DPO. Lo único documentado es que el modelo corresponde a LiquidAI/LFM3-Omni-2B y que la variante publicada por Xylolabs es una conversión/optimización para ejecutarse en un chip Tenstorrent Blackhole P150.

La innovación técnica documentada reside en el stack de inferencia, no en el entrenamiento: `tensix-runner` y `tensix-kernels` (con *commits* fijados en `install.sh`) sobre `ttnn==0.83.0`, con pesos en `bfp8` y compilación de kernels TT-NN por longitud de *prompt* en el directorio `.tt-cache` durante el primer arranque. El servidor es monotónica (single-request, `max_num_seqs = 1`, `max_model_len = 4224`). El repositorio auxiliar Tenstorrent-Tensix contiene datos de divergencia KL y de precisión en verificación de respuestas, pero no se reproducen en la ficha del bundle.

## Capacidades

- Generación de texto autoregresiva mediante servidor HTTP compatible con la API de OpenAI (`tt-model serve --port 20000`).
- Soporte de *tool calling* / *function calling* (verificable con `tt-model check --tools`).
- Streaming de respuestas con preservación de listas en el *stream* y ocultación de cadenas de parada (según el changelog de 2026-12-30).
- Tipos de argumentos preservados en las llamadas a herramientas (según el changelog de 2026-12-30).
- Capacidades de omni-modalidad, visión o audio: no disponibles en la documentación del bundle (el nombre del modelo base sugiere "Omni", pero no se especifica qué modalidades cubre realmente en este despliegue).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de texto en borde con Blackhole: servir un modelo de 2B en un dispositivo QuietBox 2 o P150 con una ventana de 4.224 tokens cubre conversaciones cortas y tareas de resumen sobre documentos pequeños sin salir del hardware local.
- Automatización con herramientas en entornos aislados: el soporte de *tool calling* y la preservación de tipos de argumentos permiten orquestar llamadas a APIs o scripts locales desde un servidor OpenAI-compatible.
- Prototipado de agentes de uno o dos pasos: con `max_num_seqs = 1` el modelo está pensado para uso secuencial, adecuado para pruebas de flujo agente (planificación + ejecución) en una máquina de desarrollo.
- Integración en pipelines de CI/CD de modelos: el paquete `tt-model` permite `pull`, `serve`, `check` y `stop` de forma reproducible (requiere Linux x86_64, TT-KMD >= 2.11), útil para validar regresiones de precisión o latencia.
- Evaluación de cuantización `bfp8` frente a los pesos originales: el repositorio auxiliar publica divergencia KL y precisión de respuesta, lo que permite comparar el impacto de la cuantización en tareas de generación y de llamada a funciones.
- Servicio de inferencia de baja concurrencia con presupuesto de potencia limitado: el rendimiento medido (61,0 ms de TTFT, 87,21 tok/s, 50 W en un chip P150) encaja en escenarios de una sola petición simultánea donde importa el consumo.
- Ejecución local con fines de investigación: permite experimentar con el modelo LiquidAI LFM3-Omni-2B sin GPU NVIDIA, siempre que se disponga de un Blackhole P150.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card del bundle (medidos en QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP y `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 61,0 | 8.388,5 | 87,21 | 50,0 | 0,544 | 1 chip bfp8; 91,79 tok/s en 512 tokens nuevos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de divergencia KL y precisión de verificación de respuestas se remiten al repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix y no se reproducen aquí.

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole `P150`; el benchmark se midió en un QuietBox 2 con 4x Blackhole `p300c` (180 W TDP).
- Sistema operativo: Linux x86_64, con TT-KMD >= 2.11 y el gestor `tt-model` (`tenstorrent/tt-model-manager`).
- Memoria de pesos: 2,10 GB en `bfp8` (según el repositorio auxiliar); no se publica el pico de VRAM total necesario.
- GPU consumer (NVIDIA/AMD): no disponible; el paquete está orientado a aceleradores Tenstorrent.
- Despliegue: `tt-model pull` / `tt-model serve` con servidor HTTP compatible con OpenAI; `install.sh` aprovisiona SFPI `7.96.0` en el entorno virtual del bundle si es necesario.
- Concurrencia: `max_num_seqs = 1` y `max_model_len = 4224`; el primer arranque compila kernels TT-NN por longitud de *prompt* en `.tt-cache`, lo que añade latencia inicial.
- Rendimiento estimado: tanto prefill de 8.388,5 tok/s y generación de 87,21 tok/s con TTFT de 61,0 ms a ISL 512 y OSL 128 con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-tt-model | 2B | 4.224 (config. del servidor) | lfm1.0 (pesos) / Apache-2.0 (scripts) | Tenstorrent Blackhole P150 | Paquete de despliegue comunitario; tool calling; 87,21 tok/s tg |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | lfm1.0 | GPU/NVIDIA y otros | Modelo base original; referencia de calidad |
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix | 2B | no disponible | lfm1.0 | Tenstorrent Blackhole | Repositorio de pesos bfp8 (2,10 GB) con KL y precisión de respuesta |

No se dispone de datos comparativos de calidad con otros modelos de 2B en la información proporcionada; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- La ficha no documenta sesgos, composición del entrenamiento ni comportamiento multilingüe del modelo base; no se puede evaluar su riesgo de sesgo a partir de este repositorio.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad o *hallucination rate*; el modelo tiene solo 2B de parámetros y una ventana de 4.224 tokens, lo que lo limita en tareas que requieren razonamiento extenso o contexto largo.
- Restricción de concurrencia: `max_num_seqs = 1` impide servir múltiples peticiones simultáneas; la latencia de la primera petición incluye compilación de kernels en `.tt-cache`.
- Dependencia de hardware específico: requiere Linux x86_64, un Blackhole P150 (o equivalente), TT-KMD >= 2.11 y `ttnn==0.83.0`; no es portable a GPU convencional sin otro paquete.
- Versiones fijadas: los *commits* de `tensix-runner` y `tensix-kernels` están pinneados en `install.sh`; actualizaciones del stack pueden romper la compatibilidad.
- Licencia: los pesos heredan `lfm1.0` (enlazada en `LICENSE-MODEL`); es necesario revisar sus términos antes de un uso comercial. Los scripts del bundle son Apache-2.0.
- Proyecto comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a dicha empresa.
- El nombre "Omni" no viene acompañado en este repositorio de documentación sobre modalidades de entrada (voz, imagen); conviene verificar las capacidades reales en la ficha del modelo base antes de asumirlas.
- Procedencia y madurez: el repositorio se creó el 2026-12-20 con 0 descargas y 0 *likes* en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-tt-model
- Licencia del modelo: https://huggingface.co/Xylolabs/LFM3-Omni-2B-tt-model/blob/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/lfm3-omni-2b-tt-model/
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
