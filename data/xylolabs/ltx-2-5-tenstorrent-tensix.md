# Xylolabs/LTX-2.5-Tenstorrent-Tensix

## Resumen

LTX-2.5-Tenstorrent-Tensix es una conversión del modelo de generación de vídeo a partir de imagen Lightricks/LTX-2.5, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent mediante la pila de software TT-NN (ttnn). No se trata de un modelo entrenado desde cero ni de un fine-tuning: es un componente cuantizado con formato de coma flotante por bloques (block floating point), orientado a la inferencia en hardware Tensix en lugar de GPU convencional.

El repositorio incluye al menos un codificador de texto cuantizado en bfloat8_b y pesos en bfloat4_b por bloques (block0), lo que sugiere una estrategia de compresión agresiva para encajar el pipeline de difusión de vídeo en la memoria y el ancho de banda de los chips Tenstorrent. El tamaño del repositorio es de 26,9 GB, coherente con un modelo de vídeo de varios miles de millones de parámetros cuantizado.

Su relevancia es doble: por un lado, demuestra la portabilidad del stack LTX-2.5 fuera del ecosistema CUDA; por otro, sirve como referencia práctica de cuantización block floating point sobre TT-NN. El acceso está restringido y sujeto a la licencia comunitaria de LTX-2.x, por lo que no es un modelo de uso libre sin condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: difusión para image-to-video, Lightricks/LTX-2.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: bfloat8_b y bfloat4_b (block0) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | pesos TT-NN / ttnn cuantizados (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo subyacente, Lightricks/LTX-2.5, es un generador de vídeo condicionado por imagen, presumiblemente basado en difusión latente con un codificador de texto asociado, tal como refleja la etiqueta "text-encoder" del repositorio. Xylolabs no aporta arquitectura propia: su trabajo consiste en portar y cuantizar los componentes del pipeline (codificador de texto y módulos de difusión) para que funcionen sobre TT-NN.

La innovación técnica del repositorio es la cuantización en coma flotante por bloques: los pesos se agrupan en bloques y cada bloque comparte un exponente, con mantisas de 8 bits (bfloat8_b) o 4 bits (bfloat4_b). Este esquema reduce el ancho de banda de memoria, crítico en aceleradores Tensix, a costa de una pérdida de precisión que no se documenta en la información disponible. No se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que no se ha reentrenado el modelo. Tampoco se detalla el proceso de calibración de la cuantización.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (pipeline image-to-video).
- Codificación de texto para condicionar la generación (componente text-encoder incluido).
- Ejecución sobre hardware Tenstorrent Tensix mediante TT-NN.
- Cuantización block floating point en bfloat8_b y bfloat4_b para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos de pensamiento, visión general ni audio.

## Casos de uso

- Prototipado de generación de vídeo en hardware Tenstorrent: permite validar pipelines image-to-video en aceleradores Tensix sin depender de GPU NVIDIA, útil para equipos que ya invierten en esa plataforma.
- Investigación en cuantización block floating point: sirve como banco de pruebas para medir el impacto de bfloat4_b y bfloat8_b en la calidad visual del vídeo generado.
- Evaluación de portabilidad de modelos de difusión: comparar el rendimiento del mismo modelo base en CUDA frente a TT-NN para decidir arquitecturas de despliegue.
- Generación de clips cortos a partir de storyboards o imágenes fijas en estudios con infraestructura Tenstorrent.
- Docencia y experimentación: el acceso restringido y la licencia comunitaria limitan su uso a entornos con aceptación explícita de condiciones, adecuado para laboratorios.
- Benchmarking interno de throughput en Tensix: medir latencia por frame y compararla con las cifras del modelo original en GPU.
- Integración en pipelines de previsualización de vídeo donde el coste energético del acelerador sea un factor decisivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con núcleos Tensix (no GPU convencional).
- VRAM: no aplica en el sentido CUDA; se requiere memoria del dispositivo Tensix, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible; el modelo no está pensado para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; los pesos en formato TT-NN no son directamente cargables en llama.cpp, Ollama ni vLLM.
- Opciones de despliegue: pila TT-NN (ttnn); no se documentan otros runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LTX-2.5-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix | ltx-2.x-community-license-agreement | Restringido (gated) |
| Lightricks/LTX-2.5 | no disponible | no disponible | GPU (CUDA) | ltx-2.x-community-license-agreement | no disponible en la informacion |
| Otros ports Tenstorrent de difusion | no disponible | no disponible | Tenstorrent Tensix | variable | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia comunitaria LTX-2.x: revisar cláusulas de uso comercial antes de desplegar en producción.
- Pérdida de calidad potencial por cuantización bfloat4_b; no se documenta la degradación respecto al modelo original.
- Formato de pesos propietario de TT-NN: no portable a ecosistemas CUDA, ROCm ni CPU.
- Sin información sobre sesgos, alucinaciones o idiomas soportados.
- Sin benchmarks publicados: no es posible estimar calidad objetiva frente al modelo base.
- Repositorio con 0 descargas y 0 likes: madurez y soporte comunitario no verificables.
- No se documentan requisitos exactos de memoria del dispositivo Tensix, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Paper referenciado (arXiv:2601.03233): https://arxiv.org/abs/2601.03233
- Documentación de TT-NN: no disponible en la informacion proporcionada.
