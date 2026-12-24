# Rootport/Nz-LTX23-weights

## Resumen

Nz-LTX23-weights es un paquete de pesos para el plugin Nz-LTX23 de AviUtl2, que permite ejecutar el modelo de generación de vídeo LTX 2.3 de Lightricks directamente desde la línea de tiempo del editor. No contiene ningún modelo entrenado por Rootport: salvo una excepción, todo son copias reorganizadas de distribuciones upstream de Lightricks, QuantStack, Kijai, Pruna AI y DepthAnything. El propósito es agrupar en un único repositorio los ficheros necesarios (muchos de ellos con acceso restringido en origen) para que puedan descargarse sin autenticación.

El componente principal es `LTX-2.3-22B-distilled-1.1-Q4_K_M.gguf`, una versión destilada de LTX 2.3 con 22.000 millones de parámetros cuantizada en Q4_K_M (unos 17,8 GB) que genera vídeo y audio de forma conjunta. El repositorio ocupa 27,2 GB e incluye además VAEs de vídeo y audio en bf16, el proyector de texto, upscalers espaciales x2 (dos métodos distintos), cuatro IC-LoRA (upscaler, control por Canny/pose/profundidad, deblur y in/outpainting) y el checkpoint Video Depth Anything Small como preprocesador.

La relevancia práctica es de integración: el paquete hace utilizable una cadena de generación de vídeo open-weight de 22B en hardware de consumo mediante cuantización GGUF, con audio nativo y control estructural por IC-LoRA, dentro de un flujo de edición en escritorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (LTX-2, modelo de generación de vídeo y audio; detalles de arquitectura no presentes en la información proporcionada) |
| Parámetros totales | 21.005.004.544 (metadatos del Hub para los pesos completos) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); componentes auxiliares en bf16 |
| Idiomas soportados | ja, en |
| Licencia | ltx-2-community-license-agreement (etiqueta Hub: other); Video Depth Anything Small bajo Apache 2.0 |
| Formato de pesos | GGUF (modelo principal); safetensors (VAEs, proyector de texto, upscalers, IC-LoRA); .pth (preprocesador VDA) |

## Arquitectura y entrenamiento

La ficha no aporta descripción arquitectónica del modelo subyacente. Según la model card, LTX 2.3 es el modelo de generación de vídeo de Lightricks y su rasgo técnico destacado es la generación simultánea de vídeo y audio: el repositorio incluye dos VAEs separados (`LTX23_video_vae_bf16.safetensors` y `LTX23_audio_vae_bf16.safetensors`) y un proyector de texto (`ltx-2.3_text_projection_bf16.safetensors`) que convierte el prompt a la representación manejada por el generador. El paquete no entrena ni ajusta nada: Rootport declara explícitamente que solo redistribuye material upstream.

Los pesos del generador provienen de la cuantización a GGUF realizada por QuantStack a partir de la versión destilada 1.1 de 22B. Sobre esa base se añaden cuatro IC-LoRA (In-Context LoRA, pesos incrementales de bajo rango para especializar el modelo sin reentrenarlo): ampliación de resolución x2 por método de píxeles, control (union-control) a partir de mapas de Canny, pose o profundidad, deblur sin preprocesado y un combinador de inpainting/outpainting guiado por máscara verde. El preprocesador de profundidad, Video Depth Anything Small, es un proyecto independiente de ByteDance y DepthAnything, no entrenado por Lightricks.

La única transformación propia del autor es el decodificador PrunaVAED: un extracto del decodificador de PrunaAI/PrunaVAED (revisión `4baacd7ef66a6131439542c1f05872afe042e128`) al que se le han renombrado las claves del state_dict para que Nz-Videomni lo cargue, generado con la herramienta Nz-GGUF-Converter-LTX23 v1.1.0. Los valores de los pesos no se han modificado y el encoder se sigue tomando del VAE de vídeo original. PrunaVAED es, según la fuente, una versión podada y destilada del decodificador del VAE de vídeo, ofrecida como alternativa más rápida.

## Capacidades

- Text-to-video: generación de clips a partir de un prompt de texto mediante el GGUF destilado de 22B.
- Generación conjunta de vídeo y audio, con VAE independiente para cada modalidad.
- Escalado de resolución x2 mediante dos vías: el upscaler espacial `ltx-2.3-spatial-upscaler-x2-1.1.safetensors` y la IC-LoRA `pixel-spatial-upscaler-x2-0.9`.
- Control estructural de la generación con la IC-LoRA union-control: bocetos de Canny, mapas de pose del sujeto y mapas de profundidad.
- Preprocesado de profundidad con Video Depth Anything Small (vits) para alimentar la anterior.
- Restauración de nitidez con la IC-LoRA deblur, que acepta vídeo borroso como referencia sin preprocesado.
- Inpainting y outpainting de vídeo con la IC-LoRA in-outpainting y máscaras verdes.
- Integración directa en la línea de tiempo de AviUtl2 mediante el plugin Nz-LTX23.
- Instalación automática de todos los pesos por la red mediante `setup.bat`.
- No se documentan en la fuente capacidades de tool calling, agentes, razonamiento multi-paso ni visión aislada.

## Casos de uso

- Generación de clips con sonido sincronizado: usar el par de VAEs de vídeo y audio con el GGUF Q4_K_M para producir escenas breves con audio derivado del mismo prompt, aprovechando que se ejecuta en VRAM de gama de consumo.
- Mezcla de vídeo generado con material rodado en AviUtl2: insertar clips generados sobre la línea de tiempo del plugin y combinarlos con pistas existentes, que es el objetivo declarado de Nz-LTX23.
- Ampliación de resolución de material generado: aplicar el upscaler x2 o la IC-LoRA pixel-spatial-upscaler-x2-0.9 a clips de baja resolución antes de exportar, eligiendo entre los dos métodos según coste y calidad.
- Reconstrucción facial en archivos de archivo: pasar material borroso o de baja calidad por la IC-LoRA deblur directamente, sin etapa de preprocesado, y recuperar detalle antes del montaje.
- Continuación de planos (outpainting): extender un plano corto hacia fuera del encuadre con la IC-LoRA in-outpainting usando vídeo con zona verde como referencia, útil para reencuadrar material de archivo a formatos horizontales o verticales.
- Eliminación o sustitución de elementos (inpainting): pintar de verde el objeto o zona a reemplazar en el vídeo de referencia y regenerar únicamente esa región, por ejemplo para retirar rótulos o elementos no deseados de un plano.
- Control de movimiento a partir de referencias: extraer con Video Depth Anything Small el mapa de profundidad de un vídeo de referencia y combinarlo con la IC-LoRA union-control para guiar la cámara y la composición de la escena generada, así como usar mapas de pose o Canny con el mismo fin.
- Prototipado rápido de escenas para preproducción: generar planos de baja resolución con ruido controlado de contexto y validar encuadres antes de usar un pipeline de mayor presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El GGUF del generador pesa unos 17,8 GB, por lo que la VRAM mínima para inferencia en Q4_K_M se sitúa en el entorno de 18 a 20 GB, a los que hay que sumar los VAEs en bf16, el proyector de texto, los upscalers y las IC-LoRA cargados.
- La fuente afirma que el Q4_K_M destilado "funciona en la memoria de vídeo de un PC de juegos común", sin dar modelos concretos de GPU.
- No cabe en GPU de consumo con 8 o 12 GB; sería necesaria una tarjeta de 24 GB o más, como RTX 3090, RTX 4090, RTX 5090 o perfiles profesionales equivalentes; no se especifican GPUs recomendadas en la información disponible.
- No se mencionan opciones de despliegue tipo vLLM, TGI o llama.cpp; el runtime es Nz-Videomni a través del plugin Nz-LTX23 de AviUtl2, instalado con `setup.bat` o colocando manualmente los ficheros en `models/LTX23/` y `models/Preprocessors/VDA/`.
- Latencia y throughput: no disponible.
- Se ofrece una vía de aceleración del decodificador del VAE con PrunaVAED, seleccionable en la configuración del plugin.

## Comparativa con modelos similares

No se han incluido en la información proporcionada datos de referencia sobre modelos comparables de generación de vídeo de la misma categoría (mismo tamaño o misma tarea). La única relación explícita en el repositorio es con su modelo base: `Lightricks/LTX-2.3`, del que este paquete redistribuye pesos (en versión destilada 1.1 cuantizada a Q4_K_M y componentes bf16). Otras alternativas: no disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo original: son redistribuciones de pesos ajenos, por lo que su calidad y sus sesgos son los de LTX 2.3, QuantStack, Kijai, Pruna AI y Video Depth Anything, no los del autor.
- La licencia aplicable a la práctica totalidad de los ficheros es la LTX-2 Community License Agreement, que no es una licencia de código abierto estándar (etiqueta Hub `other` por `license_name`); hay que revisar sus términos antes de cualquier uso comercial. El checkpoint de Video Depth Anything Small es Apache 2.0 y mantiene su propia licencia.
- El repositorio está marcado explícitamente como no oficial y no aprobado ni avalado por Lightricks.
- Riesgo de alucinación del modelo generativo: no se proporcionan evaluaciones cuantitativas, por lo que no hay métricas públicas aquí sobre fidelidad al prompt ni sobre artefactos.
- Únicamente se declaran los idiomas ja y en; no hay garantía de calidad en castellano ni en otros idiomas.
- El paquete está orientado a Windows/AviUtl2: la estructura de directorios, el script `setup.bat` y el plugin son específicos de esa herramienta, y el uso fuera de ella exige adaptación manual.
- El decodificador PrunaVAED ha sido convertido y renombrado por el autor; aunque declara que los valores de los pesos no se han tocado, es un fichero transformado y no una copia literal, lo que añade un punto de validación propio en producción.
- La cuantización Q4_K_M introduce pérdida de calidad respecto a los pesos bf16 originales.
- No hay datos de benchmarks ni de latencia, por lo que cualquier decisión productiva requiere medir en el hardware objetivo.
- El modelo base está en repositorio con acceso restringido en origen; este paquete existe precisamente para sortear esa barrera, lo que conviene verificar frente a los términos de acceso de Lightricks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rootport/Nz-LTX23-weights
- Plugin Nz-LTX23 / backend Nz-Videomni: https://github.com/Rootport-AI/Nz-Videomni
- Herramienta de conversión Nz-GGUF-Converter-LTX23: https://github.com/Rootport-AI/Nz-GGUF-Converter-LTX23
- Modelo base Lightricks/LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- IC-LoRA Pixel-Spatial-Upscaler: https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Pixel-Spatial-Upscaler
- IC-LoRA Union-Control: https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Union-Control
- IC-LoRA Deblur: https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Deblur
- IC-LoRA In-Outpainting: https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-In-Outpainting
- Cuantización GGUF original, QuantStack/LTX-2.3-GGUF: https://huggingface.co/QuantStack/LTX-2.3-GGUF
- VAE y proyector de texto, Kijai/LTX2.3_comfy: https://huggingface.co/Kijai/LTX2.3_comfy
- Video Depth Anything (repositorio): https://github.com/DepthAnything/Video-Depth-Anything
- Checkpoint Video Depth Anything Small: https://huggingface.co/depth-anything/Video-Depth-Anything-Small
- PrunaAI/PrunaVAED: https://huggingface.co/PrunaAI/PrunaVAED
