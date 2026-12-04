# shin91/sdxs-512-0.9-webcomfy-q4f16

## Resumen

SDXS-512-0.9 WebComfy ONNX (`q4f16`) es una conversion ONNX lista para WebGPU del modelo de difusion latente de un solo paso `IDKiro/sdxs-512-0.9`, empaquetada por el usuario `shin91` para su ejecucion en el navegador sin instalacion, dentro de la aplicacion WebComfy Mobile. El modelo original, descrito en el paper SDXS (Song et al., arXiv:2403.16627), genera imagenes de 512x512 pixeles en una sola evaluacion del UNet, lo que reduce drasticamente el coste computacional frente a los modelos de difusion clasicos de 20-50 pasos.

El paquete incluye el tokenizador CLIP, el codificador de texto CLIP cuantizado a 4 bits con matrices en FP16 (`MatMulNBits`), el UNet de un paso tambien cuantizado (`q4f16`) y un decodificador VAE de tipo `AutoencoderTiny` (TAESD) en FP32. El conjunto ocupa aproximadamente 691,8 MB, lo que lo hace viable para su descarga y cache en el almacenamiento OPFS del navegador, incluso en dispositivos moviles.

Su relevancia actual radica en que demuestra un flujo completo de inferencia de difusion en cliente (WebGPU + ONNX Runtime Web) con cuantizacion agresiva y fidelidad numerica alta respecto a PyTorch (similitud coseno de 0,999883 en el UNet). No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue derivado del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet) de un solo paso + codificador de texto CLIP + VAE `AutoencoderTiny` (TAESD), exportada a ONNX |
| Parametros totales | no disponible (el repo pesa ~691,8 MB en pesos cuantizados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; tokenizador BPE con vocabulario de 49.408) |
| Tipos de cuantizacion | `MatMulNBits` 4 bits + FP16 (`q4f16`) en CLIP y UNet; FP32 en el decodificador TAESD |
| Idiomas soportados | no disponible (las indicaciones textuales dependen del codificador CLIP del modelo base, predominantemente ingles) |
| Licencia | CreativeML Open RAIL++-M (`openrail++`) |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), tokenizador en JSON |

## Arquitectura y entrenamiento

El modelo subyacente es SDXS-512-0.9, un modelo de difusion latente que emplea un UNet destilado para generar una imagen en un unico paso de denoising, combinado con un autoencoder ligero (`AutoencoderTiny`) que sustituye al VAE convencional para acelerar la decodificacion. La exportacion a ONNX mantiene esa estructura en tres etapas encadenadas: tokenizacion BPE, codificacion de texto con CLIP y denoising con el UNet de un paso, seguida de la decodificacion con TAESD. El paquete no incluye informacion sobre el dataset de entrenamiento original ni sobre el proceso de destilacion; esos detalles pertenecen al modelo upstream y al paper arXiv:2403.16627.

La innovacion tecnica de este artefacto es la conversion y cuantizacion: las matrices de CLIP y UNet se comprimen con `MatMulNBits` a 4 bits manteniendo las convoluciones y otros tensores en FP16, con una perdida de fidelidad medida por similitud coseno frente a PyTorch de 0,982735 (CLIP) y 0,999883 (UNet). El decodificador TAESD se mantiene en FP32 y alcanza similitud 1,000000. El resultado se ejecuta con ONNX Runtime Web sobre WebGPU, orientado a moviles y navegadores sin backend nativo.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en un solo paso de difusion.
- Codificacion de indicaciones textuales en ingles mediante CLIP (vocabulario BPE de 49.408 tokens).
- Decodificacion VAE ligera con TAESD, apta para entornos con memoria limitada.
- Ejecucion en navegador mediante ONNX Runtime Web y WebGPU, sin instalacion local.
- Cache de pesos en el sistema de archivos OPFS del navegador para evitar descargas repetidas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el comportamiento depende del codificador CLIP del modelo base.

## Casos de uso

- Demos de generacion de imagenes en navegador: el paquete permite ofrecer un generador texto-a-imagen sin backend, cargando los shards ONNX en OPFS y ejecutando la inferencia en WebGPU del dispositivo del usuario.
- Prototipado rapido de interfaces creativas: disenadores pueden probar prompts y variaciones visuales en una pagina web sin instalar Python ni dependencias CUDA.
- Aplicaciones moviles web (PWA): al ocupar ~691,8 MB y usar un UNet de un paso, es viable en telefonos con WebGPU para generar miniaturas o ilustraciones bajo demanda.
- Filtrado y generacion de contenido en el cliente: util para herramientas de edicion o composicion que necesitan imagenes de 512x512 sin enviar datos a un servidor, reduciendo exposicion de datos.
- Educacion y divulgacion: sirve para explicar el pipeline de difusion latente (tokenizador, CLIP, UNet, VAE) de forma interactiva en el navegador.
- Pruebas de cuantizacion y portabilidad: investigadores pueden evaluar la perdida de calidad de `q4f16` frente a PyTorch usando las similitudes coseno publicadas y comparar con otras exportaciones ONNX.
- Integracion en flujos de trabajo de bajo coste: generacion de imagenes de relleno o placeholders en entornos sin GPU dedicada, aprovechando la aceleracion WebGPU del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de fidelidad publicada es la similitud coseno frente a PyTorch por etapa:

| Etapa | Cuantizacion | Tamano | Similitud coseno vs PyTorch |
|---|---|---|---|
| Tokenizador | BPE (49.408) | 0,92 MB | Exacta |
| Codificador de texto CLIP | `q4f16` | 253,14 MB | 0,982735 |
| UNet de un paso | `q4f16` | 433,09 MB | 0,999883 |
| Decodificador TAESD | FP32 | 4,69 MB | 1,000000 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el conjunto de pesos ronda los 691,8 MB, por lo que la memoria necesaria en GPU es del orden de 1-2 GB incluyendo activaciones y buffers de WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada); en moviles, chips con WebGPU habilitado.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; no requiere CUDA ni drivers propietarios.
- Opciones de despliegue: ONNX Runtime Web sobre WebGPU dentro de WebComfy Mobile; tambien puede ejecutarse con otros runtimes compatibles con ONNX (por ejemplo, onnxruntime nativo) si se adapta el pipeline.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Pasos de difusion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXS-512-0.9 WebComfy ONNX (este) | no disponible (pesos ~691,8 MB) | 512x512 | 1 | openrail++ | ONNX para WebGPU |
| IDKiro/sdxs-512-0.9 (upstream) | no disponible | 512x512 | 1 | openrail++ | PyTorch / diffusers |
| Modelos de difusion latente clasicos (p. ej. Stable Diffusion 1.5) | no disponible | 512x512 | 20-50 | openrail++ | PyTorch, ONNX, GGUF |
| Modelos de difusion destilados de pocos pasos (p. ej. LCM, Turbo) | no disponible | 512x512 | 1-8 | variable | PyTorch, ONNX |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo entrenado por el autor del repo; la calidad final depende del modelo upstream `IDKiro/sdxs-512-0.9`.
- La cuantizacion `q4f16` introduce perdida numerica (similitud coseno 0,982735 en CLIP), que puede afectar a la fidelidad de las indicaciones textuales.
- Resolucion fija de 512x512; no se documenta soporte para otras resoluciones o aspect ratios.
- Idiomas soportados no disponibles; el codificador CLIP del modelo base esta orientado predominantemente al ingles.
- Riesgo de alucinacion visual y de sesgos heredados del dataset de entrenamiento original, no documentados en esta ficha.
- Licencia `openrail++` con restricciones de uso; es obligatorio revisar los terminos de CreativeML Open RAIL++-M antes de uso comercial.
- Los autores del modelo upstream no respaldan esta conversion ONNX.
- Requiere un navegador con WebGPU y suficiente almacenamiento OPFS (~691,8 MB); el rendimiento depende del dispositivo del cliente.
- No apta para tareas de razonamiento, codigo, agentes ni procesamiento de lenguaje natural general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shin91/sdxs-512-0.9-webcomfy-q4f16
- Modelo base: https://huggingface.co/IDKiro/sdxs-512-0.9
- Paper SDXS (arXiv:2403.16627): https://arxiv.org/abs/2403.16627
- Demo WebComfy Mobile: https://hobby-programmer-5000.github.io/web-comfy/
- Repositorio WebComfy en GitHub: https://github.com/hobby-programmer-5000/web-comfy
- Script de exportacion: https://github.com/hobby-programmer-5000/web-comfy/blob/main/colab/export_webcomfy_models.py
