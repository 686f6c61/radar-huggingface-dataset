# UGREENDEV/RK182X-LLM-MiniCPM5-1B

## Resumen

RK182X-LLM-MiniCPM5-1B es una conversión y cuantización del modelo openbmb/MiniCPM5-1B preparada por UGREENDEV para su ejecución en los NPU Rockchip RK1820 y RK1828 mediante el runtime RKNN v1.1.0. No se trata de un modelo entrenado desde cero, sino de un derivado cuantizado (relación `quantized` respecto al modelo base) empaquetado en formato RKNN y GGUF, orientado a inferencia de texto en dispositivos con aceleradores NPU de bajo consumo.

El artefacto publicado incluye una única configuración, `MiniCPM5-1B-w4a16-8-8192`, con cuantización de pesos w4a16 (4 bits en pesos, 16 bits en activaciones), 8 núcleos NPU y una ventana de contexto de 8192 tokens con KVCache en fp16. El repositorio ocupa aproximadamente 1,0 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo original.

Su relevancia radica en que permite desplegar un LLM de aproximadamente 1000 millones de parámetros en hardware embebido Rockchip con NPU dedicada, un escenario donde las alternativas en formato estándar (safetensors o GGUF para CPU/GPU) no aprovechan la aceleración del chip. La ficha se centra en la información disponible en la model card y en los metadatos de Hugging Face; los detalles de entrenamiento del modelo base no están documentados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado cuantizado de openbmb/MiniCPM5-1B; no se detalla en la model card) |
| Parametros totales | no disponible de forma explícita; el identificador del modelo base indica 1B (aproximadamente 1000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (8k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base; aplican además los términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0) y GGUF (según tags del repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni el proceso de entrenamiento. Se sabe que el artefacto es una conversión RKNN de `openbmb/MiniCPM5-1B`, con relación `base_model_relation: quantized`, lo que implica que el modelo original fue entrenado por el equipo de OpenBMB y posteriormente convertido y cuantizado por UGREENDEV para el runtime RKNN v1.1.0.

La configuración publicada, `MiniCPM5-1B-w4a16-8-8192`, aplica cuantización w4a16 y distribuye la inferencia sobre 8 núcleos NPU, con una ventana de contexto de 8192 tokens y KVCache en fp16. No se documentan en esta ficha el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se describen innovaciones técnicas específicas de la conversión más allá de la cuantización y el empaquetado para RKNN.

## Capacidades

- Generación de texto conversacional, según el pipeline `text-generation` y la etiqueta `conversational` del repositorio.
- Inferencia acelerada en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Soporte de contexto de hasta 8192 tokens con KVCache en fp16.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos: el modelo puede ejecutarse en NPU RK1820/RK1828 con una ventana de 8192 tokens, adecuada para diálogos multi-turno en equipos de bajo consumo como routers, cámaras inteligentes o dispositivos IoT con pantalla.
- Procesamiento de texto en el borde (edge computing): al estar cuantizado en w4a16 y ocupar aproximadamente 1 GB, permite generar resúmenes, respuestas o clasificaciones localmente sin depender de la nube.
- Automatización de tareas en dispositivos UGREEN con chip Rockchip: integración directa con el runtime RKNN v1.1.0 para funciones de asistencia por voz o texto en productos de la marca.
- Prototipado de aplicaciones de IA en hardware Rockchip: útil para desarrolladores que quieran validar flujos de inferencia LLM sobre NPU antes de pasar a modelos mayores.
- Generación de texto en kioscos o terminales industriales: con 8k de contexto y cuantización de 4 bits, es viable para interfaces de atención al usuario en entornos con recursos limitados.
- Evaluación comparativa de cuantización w4a16 frente al modelo base: permite medir la pérdida de calidad de la conversión RKNN respecto a `openbmb/MiniCPM5-1B` en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa aproximadamente 1,0 GB; la inferencia se ejecuta en NPU, por lo que el requisito principal es memoria del sistema y del NPU, no VRAM de GPU.
- GPU recomendadas: no aplica; el modelo está pensado para NPU Rockchip RK1820 y RK1828.
- Compatibilidad con GPU de consumo: no disponible; el formato RKNN no está orientado a GPU convencionales. El tag `gguf` sugiere que podría existir una variante para CPU, pero no se documenta en la model card.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver correspondiente; verificación de versión mediante `rknn-smi -v`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-LLM-MiniCPM5-1B (este) | ~1B (según modelo base) | 8192 | RKNN, GGUF | Apache 2.0 | Hugging Face (UGREENDEV) |
| openbmb/MiniCPM5-1B | ~1B | no disponible | safetensors (modelo base) | Apache 2.0 | Hugging Face (openbmb) |
| Alternativas de ~1B en formato GGUF | no disponible | no disponible | GGUF | variable | no disponible |

La comparación directa más relevante es con el modelo base `openbmb/MiniCPM5-1B`, del que este artefacto es una conversión cuantizada. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a los chips RK1820 y RK1828; no es desplegable en GPU o CPU genéricas sin una conversión adicional.
- Es obligatorio usar la versión de RKNN Runtime y driver compatible (v1.1.0); una versión incorrecta puede impedir la ejecución.
- Los archivos de la configuración seleccionada deben usarse conjuntamente; mezclar ficheros de distintas configuraciones no está soportado.
- La cuantización w4a16 puede introducir degradación de calidad respecto al modelo base; no se publican métricas que cuantifiquen esta pérdida.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero aplican además los términos de licencia del RKNN Toolkit y del RKNN Runtime, que deben revisarse antes de producción.
- Se recomienda verificar la integridad de los archivos con `sha256sum -c SHA256SUMS` antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-MiniCPM5-1B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Documentación de configuración (inglés): `MiniCPM5-1B-w4a16-8-8192/README.md` dentro del repositorio
- Documentación de configuración (chino): `MiniCPM5-1B-w4a16-8-8192/README_CN.md` dentro del repositorio
- Licencia y avisos: `LICENSE` y `Notice` en la raíz del repositorio
