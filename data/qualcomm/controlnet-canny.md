# qualcomm/ControlNet-Canny

## Resumen

ControlNet-Canny es una adaptación del modelo ControlNet original de lllyasviel, empaquetada y optimizada por Qualcomm para su ejecución en dispositivos con hardware Snapdragon y Dragonwing. ControlNet añade un condicionamiento espacial a Stable Diffusion: a partir de una imagen de entrada procesada con el detector de bordes Canny, guía la generación de una imagen nueva que respeta la estructura de contornos del original, permitiendo control preciso sobre la composición frente al texto libre.

El repositorio no contiene los pesos originales en formato de entrenamiento, sino artefactos precompilados para el runtime QNN de Qualcomm (Qualcomm AI Engine Direct Runtime, QAIRT) en precisión w8a16, listos para desplegar en chipsets móviles y de cómputo de borde. Esto lo convierte en una pieza de infraestructura para inferencia on-device más que en un modelo para investigación o fine-tuning.

Es relevante para desarrolladores que necesiten generación de imagen condicionada por estructura en Android, IoT industrial o portátiles ARM con Snapdragon X, sin depender de la nube. La licencia Apache 2.0 y la integración con la librería ai-hub-models facilitan la exportación con configuraciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet sobre Stable Diffusion (difusión latente con rama de control espacial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits); se menciona también QNN_CONTEXT_BINARY en w8a1 |
| Idiomas soportados | no disponible (el prompt de texto depende del modelo de texto subyacente) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX precompilado para QNN (PRECOMPILED_QNN_ONNX) y binarios de contexto QNN |

## Arquitectura y entrenamiento

ControlNet replica los bloques del encoder de Stable Diffusion y los conecta mediante conexiones de suma cero ("zero convolutions") al UNet congelado, de modo que la rama de control aprende a inyectar la condición espacial sin degradar el modelo base. La condición en esta variante es un mapa de bordes Canny extraído de la imagen de referencia. El entrenamiento original corresponde al trabajo publicado en el paper arXiv:2302.05543 (Adding Conditional Control to Text-to-Image Diffusion Models), y Qualcomm no documenta un reentrenamiento propio: su aportación es la exportación, compilación y perfilado con Qualcomm AI Hub Workbench.

La innovación práctica del repositorio está en el despliegue: los artefactos se compilan para el acelerador Hexagon NPU mediante QAIRT 2.50/2.51 y ONNX Runtime 1.30.0, con cuantización w8a16 para reducir huella de memoria y latencia. Se ofrecen binarios específicos por chipset (Snapdragon 8 Elite Gen 5, 8 Elite, 8 Gen 3, 8 Gen 1, 7 Gen 4, X Elite, X2 Elite, X Plus, Dragonwing QCS6490, QCS8550, QCM6690, QCS9075, IQ-8275), lo que implica compilación estática por plataforma y no un único grafo portable.

## Capacidades

- Generación de imagen condicionada por mapa de bordes Canny a partir de un prompt de texto.
- Síntesis de alta resolución on-device según la model card.
- Control estructural fino: preserva contornos y composición de la imagen de referencia.
- Ejecución en NPU Hexagon mediante QNN, sin GPU dedicada.
- Integración con la librería ai-hub-models para exportar con configuraciones propias.
- Perfilado y evaluación remotos vía Qualcomm AI Hub Workbench.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no documentadas; dependen del codificador de texto de Stable Diffusion empleado, no especificado en la información disponible.

## Casos de uso

- Prototipado de ilustración en apps Android: el usuario dibuja un boceto, se extraen bordes Canny y el modelo genera una imagen coloreada que respeta el trazo, todo en el dispositivo y sin enviar datos a la nube.
- Edición de imagen en tiempo real en móvil: recolorear o reestilizar una foto manteniendo su estructura, útil en apps de retoque que requieren privacidad y baja latencia.
- Diseño de producto asistido: a partir de un wireframe o silueta, generar variantes visuales para iterar conceptos antes de pasar a renderizado 3D.
- Generación de assets para videojuegos en dispositivos de borde: crear texturas o sprites coherentes con un contorno de referencia en portátiles Snapdragon X sin conexión.
- Automatización industrial con Dragonwing: inspección visual o generación de imágenes sintéticas de piezas a partir de contornos capturados por cámara, en entornos sin conectividad.
- Demos y experiencias interactivas en ferias o retail: instalaciones donde el visitante dibuja y obtiene una imagen generada al instante en hardware móvil.
- Investigación en eficiencia de difusión: banco de pruebas para medir latencia y consumo de ControlNet cuantizado en NPU frente a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una sección de "performance summary" con métricas por dispositivo en Qualcomm AI Hub, pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Hexagon de SoC Qualcomm, no en GPU convencional.
- Chipsets soportados: Snapdragon 8 Elite Gen 5 (incl. variantes For Galaxy y Extreme Gen 6), 8 Elite Gen 6, 8 Elite, 8 Gen 3, 8 Gen 1, 7 Gen 4; Snapdragon X Elite, X2 Elite, X Plus 8-Core; Dragonwing QCS6490, QCS8550, QCM6690, QCS9075, IQ-8275.
- No cabe en GPU de consumo tipo RTX 4090 mediante estos artefactos; para esa vía habría que usar los pesos originales de ControlNet, no incluidos aquí.
- Despliegue: QNN con QAIRT 2.50/2.51 y ONNX Runtime 1.30.0; exportación vía ai-hub-models.
- Latencia y throughput: no disponibles en la información proporcionada; consultar el perfilado por dispositivo en AI Hub Workbench.

## Comparativa con modelos similares

| Modelo | Tipo de control | Formato | Licencia | Despliegue objetivo |
|---|---|---|---|---|
| ControlNet-Canny (qualcomm) | Bordes Canny | ONNX/QNN precompilado w8a16 | Apache 2.0 | NPU Qualcomm |
| ControlNet original (lllyasviel) | Bordes Canny | PyTorch/safetensors | Apache 2.0 | GPU CUDA |
| ControlNet Depth / OpenPose | Profundidad / poses | PyTorch/safetensors | Apache 2.0 | GPU CUDA |

La diferencia clave frente a las variantes originales es el empaquetado para NPU y la cuantización; en calidad de generación se espera un comportamiento equivalente al ControlNet-Canny de referencia, aunque no se aportan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Artefactos atados a chipset y versión de SDK: un binario compilado para un SoC concreto no es portable a otro.
- La cuantización w8a16 puede introducir pérdida de calidad frente a los pesos en fp16/fp32 originales; no se documenta el delta.
- Dependencia de un detector Canny externo cuyo umbral afecta directamente al resultado; no se especifica la configuración usada.
- El repositorio pesa 87,6 GB por acumulación de binarios por plataforma; no es adecuado para clonado ligero.
- Sin información sobre sesgos del modelo base ni sobre el dataset de entrenamiento original en esta ficha.
- Riesgo de generación de contenido no deseado inherente a los modelos de difusión; se recomienda filtrado en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo Stable Diffusion subyacente y de los artefactos de Qualcomm.
- No es un modelo de lenguaje: no admite instrucciones conversacionales ni razonamiento simbólico.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ControlNet-Canny
- Repositorio ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/controlnet_canny
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original de ControlNet: https://github.com/lllyasviel/ControlNet
- Paper: https://arxiv.org/abs/2302.05543
- Qualcomm: https://www.qualcomm.com/
