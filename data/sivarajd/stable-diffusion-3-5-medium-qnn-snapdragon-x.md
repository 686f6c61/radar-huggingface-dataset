# sivarajd/stable-diffusion-3.5-medium-qnn-snapdragon-x

## Resumen

Stable Diffusion 3.5 Medium para la NPU Snapdragon X es una conversión del modelo text-to-image de Stability AI que ejecuta la totalidad del pipeline de difusión sobre la NPU Hexagon de portátiles con Snapdragon X Elite o X Plus (Windows on ARM). Lo desarrolla el usuario sivarajd y se distribuye como un conjunto de binarios QNN compilados, sin necesidad de GPU dedicada, sin cloud y sin PyTorch en tiempo de inferencia. Resuelve el problema de generar imágenes de forma local en hardware ARM de bajo consumo, un escenario hasta ahora poco cubierto por las herramientas habituales de difusión.

El modelo mantiene la arquitectura MMDiT de SD 3.5 Medium pero la reescribe para que sea eficiente en la NPU: se eliminan operaciones elementales costosas y se reorganiza la atención. El transformer se cuantiza a w8a16, mientras que los codificadores CLIP y el decodificador VAE se ejecutan en fp16 sobre el HTP. El resultado son tiempos de aproximadamente 2 a 2,5 minutos por imagen a 20 pasos, con un pico de RAM de unos 5,5 GB y una carga inicial de 11 segundos.

Es relevante ahora porque demuestra que SD 3.5 Medium puede correr íntegramente en la NPU de un portátil Copilot+ PC sin GPU, con cinco resoluciones fijas que incluyen 16:9 y 9:16 para fotogramas de vídeo. La limitación principal es la ausencia del codificador T5, que reduce la adherencia al prompt a 75 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (transformer de difusión multimodal) convertido a QNN context binaries |
| Parametros totales | no disponible (corresponde a SD 3.5 Medium; el repo no detalla el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 75 tokens de prompt (solo CLIP-L y CLIP-G; sin T5) |
| Tipos de cuantizacion | w8a16 en el transformer; fp16 en CLIP-L, CLIP-G y VAE decoder |
| Idiomas soportados | no disponible |
| Licencia | stabilityai-ai-community (license: other) |
| Formato de pesos | binarios QNN (.bin), safetensors (time_text_embed), tokenizers CLIP |
| Resoluciones soportadas | 1024x1024, 1152x896, 896x1152, 1408x768, 768x1408 |
| Pasos de muestreo | 16-20 recomendados; CFG 4.5 |
| Tamano del repo | 14,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el MMDiT de Stable Diffusion 3.5 Medium, un transformer de difusión con bloques de doble atención para texto e imagen. La conversión mantiene las matemáticas originales pero reescribe el grafo para la NPU: se reexpresa la atención con RMSNorm en orden head-major y la escala de query plegada, K transpuesta explícita, 4 grupos de cabezas y GELU de una sola operación (opset 20). Según el autor, el grafo coincide con PyTorch a coseno 1.000000. El transformer se exportó a ONNX en formas fijas y se dividió en cuatro partes para la exportación.

La cuantización se realizó con AI Hub produciendo modelos QDQ w8a16, calibrados sobre 64 entradas reales de denoising (16 prompts, timesteps mixtos, condicionales e incondicionales). Las cuatro partes cuantizadas se fusionaron en dos mitades porque un único grafo excede la memoria por contexto de la NPU (unos 3,75 GB). La compilación se hizo a qnn_dlc y el enlazado a context binaries con QAIRT 2.52 y Hexagon v73. No se detalla el entrenamiento original del modelo base en la información disponible; esta conversión no reentrena, solo reescribe y cuantiza.

## Capacidades

- Generación de imágenes text-to-image en cinco resoluciones fijas, incluidas 16:9 y 9:16 para fotogramas de vídeo.
- Ejecución completa en NPU Hexagon de Snapdragon X Elite / X Plus, sin GPU ni PyTorch.
- Exportación a 1920x1080 mediante recorte central a 16:9 exacto (1365x768) y escalado Lanczos.
- Soporte de múltiples semillas por invocación (`--seeds`).
- Estilos artísticos variados (fotografía de fauna, linograbado, boceto al óleo) según los ejemplos del autor.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el prompt se procesa con tokenizers CLIP sin T5.
- Sin modo thinking ni visión de entrada; es exclusivamente generación de imagen.

## Casos de uso

- Generación de imágenes en portátiles sin GPU: el pipeline corre íntegramente en la NPU, por lo que un portátil Snapdragon X puede producir imágenes sin tarjeta gráfica dedicada ni conexión a la nube, útil en entornos con requisitos de privacidad.
- Creación de fotogramas para vídeo: las resoluciones 1408x768 y 768x1408 con exportación a 1920x1080 permiten generar frames 16:9 listos para montaje sin deformación.
- Prototipado de conceptos artísticos: con 20 pasos y estilos como linograbado o boceto al óleo, sirve para explorar direcciones visuales rápidamente en local.
- Ilustración de documentación técnica: la salida a 1024x1024 en unos 122 segundos permite generar imágenes de apoyo para manuales o presentaciones sin depender de servicios externos.
- Educación y demostraciones de IA en el dispositivo: al no requerir cloud ni PyTorch, es adecuado para talleres que muestran inferencia local en NPU.
- Generación por lotes de baja frecuencia: con 2-2,5 minutos por imagen, encaja en flujos donde la latencia no es crítica pero se quiere evitar el coste por API.
- Privacidad de prompts: al ejecutarse localmente, los prompts no salen del equipo, lo que resulta útil en contextos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de rendimiento medidas en un portátil Snapdragon X Elite (20 pasos, CFG 4.5, 40 llamadas al transformer por imagen):

| Tamano | Relacion | Tiempo por imagen | Llamada al transformer (parte 0 + parte 1) |
|---|---|---|---|
| 1024x1024 | 1:1 | aprox. 122 s | 2,25 s + 1,12 s |
| 1152x896 / 896x1152 | aprox. 9:7 | aprox. 127-130 s | 2,34 s + 1,10 s |
| 1408x768 / 768x1408 | 16:9 / 9:16 | aprox. 144-148 s | 2,43 s + 1,35 s |

Carga de modelos: aprox. 10-12 s, una vez por tamaño. Pico de RAM: aprox. 5,5 GB. El tiempo crece linealmente con los pasos; 8 pasos produce un denoising visiblemente incompleto.

## Requisitos de hardware

- Portátil Windows 11 ARM64 con Snapdragon X Elite o X Plus (NPU Hexagon v73).
- Python 3.12 (ARM64) y numpy para la parte de CPU.
- Aprox. 15 GB de disco para el repo completo; aprox. 2,6 GB por tamaño más 1,6 GB compartidos si se descargan solo algunas resoluciones.
- VRAM: no aplica; se ejecuta en NPU con pico de RAM de aprox. 5,5 GB.
- No cabe en GPU consumer convencional porque los binarios son específicos de QNN/Hexagon; no se distribuyen pesos en safetensors completos para PyTorch.
- Despliegue mediante el script `sd35_npu.py` y `qai_appbuilder`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia: aprox. 122-148 s por imagen a 20 pasos según resolución; carga inicial de 11-12 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resoluciones | Licencia | Despliegue |
|---|---|---|---|---|---|
| sivarajd/stable-diffusion-3.5-medium-qnn-snapdragon-x | no disponible (base SD 3.5 Medium) | 75 tokens (sin T5) | 5 fijas | stabilityai-ai-community | NPU Snapdragon X (QNN) |
| stabilityai/stable-diffusion-3.5-medium | no disponible | 75 tokens con T5 | multiples | stabilityai-ai-community | GPU/PyTorch |
| stable-diffusion-3.5-large | no disponible | 75 tokens con T5 | multiples | stabilityai-ai-community | GPU/PyTorch |

La comparativa se limita al modelo base y a la variante large de la misma familia; no se dispone de datos de benchmarks ni de recuentos de parámetros en la información proporcionada para cuantificar diferencias de rendimiento.

## Limitaciones y advertencias

- Sin codificador T5: solo CLIP-L y CLIP-G, por lo que el prompt se lee hasta 75 tokens y la adherencia es menor que en SD 3.5 completo.
- Las listas de varios objetos tienden a perder algunos; se recomienda poner el estilo primero y describir un sujeto principal.
- Solo cinco resoluciones fijas; no admite tamaños arbitrarios.
- Los tamaños con rejilla de parches de lado impar (por ejemplo 1360x768, rejilla 48x85) enlazan a contextos NPU mayores que no cargan; solo se distribuyen tamaños con lados múltiplos de 8.
- Un único programa NPU a la vez (según el texto truncado de la model card).
- Licencia stabilityai-ai-community: revisar restricciones de uso comercial en LICENSE.md antes de producción.
- Riesgo de alucinación visual y de sesgos heredados del modelo base; no se documentan sesgos específicos en la información disponible.
- Dependencia de hardware concreto (Snapdragon X Elite / X Plus); no es portable a otras NPU o GPU sin reconversión.
- Repo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sivarajd/stable-diffusion-3.5-medium-qnn-snapdragon-x
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia: LICENSE.md en el repositorio
- Ejemplos y prompts: `examples/prompts.json` en el repositorio
