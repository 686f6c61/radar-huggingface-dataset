# Pixfanthav/Image-Q21-Metheus

## Resumen

Image-Q21-Metheus es una conversion del modelo generativo de imagenes Qwen-Image-2.1-Turbo, realizada por el desarrollador independiente Pixfanthav para su motor Metheus. No es un modelo nuevo entrenado desde cero: se trata de un reempaquetado de los pesos del modelo base de Qwen en el formato y la disposicion de numeros que requiere el motor Metheus, pensado para ejecutar modelos de difusion sobre la NPU de telefonos con chip Snapdragon.

El modelo resuelve la generacion de imagenes a partir de texto (text-to-image) en dispositivos moviles con aceleracion NPU, un escenario donde los formatos habituales (safetensors en fp16/bf16) no son practicos. Para ello, los pesos del transformer se almacenan en 8 bits (carpeta `transformer_i8`) junto con el VAE, mientras que el codificador de texto se distribuye por separado en el repositorio Qwen3-VL-8B-Metheus. El repo ocupa 10,9 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada: interesa a quienes despliegan generacion de imagenes en movil mediante Metheus, pero no es cargable por software estandar (diffusers, ComfyUI, etc.) y su licencia restringe el uso a investigacion y evaluacion, sin uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (base Qwen-Image-2.1-Turbo, presumiblemente DiT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos del transformer en 8 bits (carpeta `transformer_i8`); VAE incluido; codificador de texto en repo aparte (Qwen3-VL-8B-Metheus) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement), solo uso no comercial (investigacion o evaluacion) |
| Formato de pesos | Formato propietario del motor Metheus (no safetensors/GGUF); reordenado y en otro formato numerico |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que Qwen-Image-2.1-Turbo es un modelo de generacion de imagenes de Qwen y que Image-Q21-Metheus es una conversion de ese modelo al formato del motor Metheus, que ejecuta en la NPU de Snapdragon. La conversion afecta a todos los ficheros: los pesos se almacenan en otro formato numerico y se reorganizan en la disposicion del motor; el transformer se guarda en 8 bits y el VAE se incluye en el mismo repo, mientras que el codificador de texto se publica en un repositorio distinto.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones como decodificacion especulativa o mecanismos de atencion. Todo ello corresponde al modelo base de Qwen y no aparece detallado en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline `text-to-image`), con ejecucion sobre NPU de Snapdragon a traves de Metheus.
- Pesos del transformer cuantizados a 8 bits para reducir el espacio de almacenamiento y el consumo de memoria en movil.
- VAE incluido dentro del repositorio (conversion al formato Metheus).
- Codificador de texto en un repositorio separado (Qwen3-VL-8B-Metheus).
- Soporte de tool calling, agentes, razonamiento multi-paso: no disponible (el modelo es de generacion de imagenes).
- Capacidades multilingues: no disponible.
- Cualquier capacidad especial (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generacion de imagenes en movil con NPU: el paquete esta disenado para cargarse en Metheus y ejecutarse en la NPU de telefonos Snapdragon, por lo que es adecuado para apps de creacion visual en dispositivo sin depender de la nube.
- Experimentacion en investigacion de difusion: dado el licenciamiento de investigacion, permite evaluar generacion text-to-image cuantizada a 8 bits en hardware de bajo consumo energetico.
- Prototipos de pipelines de conversion: sirve como referencia de como se reorganizan los pesos de Qwen-Image para un motor NPU propietario.
- Demostraciones academicas de IA en movil: util en entornos docentes o de investigacion donde se quiera mostrar inferencia local en telefono.
- Integracion en la aplicacion Metheus: uso directo dentro del proyecto Pixfanthav/Metheus como modelo de generacion de imagenes.
- Evaluacion comparativa de cuantizacion: permite medir perdida de calidad al pasar pesos del modelo base a 8 bits en el formato del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de telefonos Snapdragon (unico entorno contemplado por la conversion).
- VRAM estimada: no disponible. El repo pesa 10,9 GB, pero la model card no documenta la memoria que ocupan en ejecucion el transformer de 8 bits, el VAE ni el codificador de texto.
- GPU recomendadas: no aplica segun la model card; no se indica compatibilidad con GPU de escritorio (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: exclusivamente Metheus (github.com/Pixfanthav/Metheus); los ficheros no estan pensados para cargarse con diffusers, vLLM, llama.cpp, Ollama, TGI ni otro software.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Image-Q21-Metheus | no disponible | no disponible | Formato Metheus, transformer en 8 bits | qwen-research (solo no comercial) | NPU de Snapdragon via Metheus |
| Qwen-Image-2.1-Turbo (base) | no disponible | no disponible | Safetensors (presumiblemente) | qwen-research | Inferencia en infraestructura estandar |
| Qwen3-VL-8B-Metheus (codificador de texto asociado) | no disponible | no disponible | Formato Metheus | no disponible | Codificador de texto para Metheus |

## Limitaciones y advertencias

- Formato exclusivo de Metheus: los ficheros no son cargables por diffusers ni por otras herramientas estandar; su uso queda restringido a esa aplicacion.
- Licencia restrictiva: la Qwen Research License Agreement limita el uso a investigacion o evaluacion (no comercial); cualquier produccion comercial requeriria una licencia distinta del titular de Qwen.
- No es un producto oficial de Qwen: la conversion la ha realizado un tercero (Pixfanthav) y Metheus no esta respaldado por los creadores del modelo base.
- Sin garantias: el modelo se proporciona "sin garantia" y no se documenta calidad, sesgos ni degradaciones introducidas por la cuantizacion a 8 bits y la reorganizacion de pesos.
- Riesgo de alucinacion visual: no disponible en la model card; no hay evaluacion de calidad de imagen publicada.
- Idiomas y contexto: no disponibles; no se indica que idiomas comprende el modelo ni la longitud de prompt maxima.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; falta evidencia de uso o validacion comunitaria.
- Requiere un segundo repositorio (Qwen3-VL-8B-Metheus) para el codificador de texto; un despliegue incompleto no generara imagenes correctas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pixfanthav/Image-Q21-Metheus
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Aplicacion Metheus: https://github.com/Pixfanthav/Metheus
- Repositorio del codificador de texto: Qwen3-VL-8B-Metheus (referenciado en la model card, sin enlace directo en la informacion disponible)
- Licencia y NOTICE: ficheros LICENSE y NOTICE incluidos en el repositorio de Hugging Face
