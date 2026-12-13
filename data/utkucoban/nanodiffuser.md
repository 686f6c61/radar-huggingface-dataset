# utkucoban/NanoDiffuser

## Resumen

NanoDiffuser es un modelo de difusion texto-a-imagen derivado de Stable Diffusion, modificado y cuantizado por el desarrollador utkucoban para ejecutarse integramente en el navegador del usuario mediante WebGPU. El paquete no introduce entrenamiento ni ajuste fino adicional: su aportacion es la conversion a grafos ONNX compactos, la cuantizacion de precision mixta y una canalizacion de inferencia en JavaScript que genera imagenes de 512 x 512 en un unico paso de denoising, con la guia libre de clasificador desactivada.

La relevancia del modelo reside en su presupuesto de tamano: aproximadamente 382 MiB de activos (unos 400,5 MB en unidades decimales), que cubren grafos de inferencia, pesos, tokenizador y configuracion, excluyendo los recursos JavaScript y WebAssembly. El repositorio completo ocupa 0,4 GB. Esto permite servir la generacion de imagenes como ficheros estaticos, sin servidor de inferencia, sin clave de API y sin GPU en el lado del servidor, aprovechando la GPU del visitante a traves de WebGPU.

El modelo esta pensado para demostraciones ligeras y experimentacion con inferencia local en el navegador, no como sustituto de un modelo de difusion completo. Su calidad esta acotada por el paso unico de muestreo y por la cuantizacion agresiva de los componentes principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente basada en Stable Diffusion modificada (CLIP + U-Net + decodificador TAESD), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (tokenizador CLIP) |
| Tipos de cuantizacion | Q4 weight-only asimetrica en CLIP y U-Net (block size 128, formato QOperator, accuracy_level=2); INT8 por canal de salida en convoluciones del U-Net; FP16 en decodificador y en capas seleccionadas |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | openrail++ |
| Formato de pesos | ONNX con pesos externos en ficheros `.data`; tokenizador y configuracion incluidos |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de difusion latente de Stable Diffusion: un codificador de texto CLIP que produce embeddings de forma `[1, 77, 768]`, un denoiser U-Net que recibe el latente ruidoso de forma `[1, 4, 64, 64]` junto con los embeddings y el timestep 999, y un decodificador TAESD (`AutoencoderTiny`) en FP16 que convierte el latente denoised en pixeles. El muestreo es de un unico paso, con coeficientes de un scheduler DEIS exportados como contrato fijo: `initNoiseSigma` 1.0, `modelInputScale` 1.0, `sampleCoefficient` 14.642590522766113 y `outputCoefficient` -14.579278945922852.

No se realizo entrenamiento ni ajuste fino para este paquete. El trabajo consiste en conversion y cuantizacion: CLIP se exporta en FP32 y se cuantiza a Q4 asimetrico en operaciones MatMul y Gather elegibles (63,36 MiB); el U-Net se exporta en FP16 con pesos matriciales Q4 y almacenamiento INT8 por canal de salida en convoluciones (312,71 MiB), manteniendo FP16 en convoluciones de entrada/salida y proyecciones de timestep; TAESD se exporta en FP16 (2,36 MiB). Las convoluciones INT8 reducen el almacenamiento pero se ejecutan en coma flotante. El U-Net usa opset 21 para compatibilidad de escalas de desquantizacion FP16, y se emplea el `AttnProcessor` explicito de Diffusers durante la exportacion. La inferencia corre sobre ONNX Runtime Web con WebGPU, con tokenizacion mediante Transformers.js y orquestacion en JavaScript.

## Capacidades

- Generacion de imagenes texto-a-imagen de 512 x 512 pixeles RGB, descargables como PNG.
- Muestreo de un solo paso de denoising, sin guia libre de clasificador, lo que reduce coste computacional a cambio de control limitado sobre el prompt.
- Ejecucion local en el navegador mediante WebGPU, sin backend de inferencia.
- Prompts en ingles, truncados o rellenados a 77 tokens.
- Semillas fijas reproducibles en la secuencia de ruido JavaScript, aunque no identicas a nivel de pixel respecto a PyTorch ni entre distintas implementaciones de navegador y GPU.
- No dispone de tool calling, soporte de agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Demostracion web de generacion de imagenes sin coste de servidor: al servirse como ficheros estaticos (HTML, CSS, JavaScript, WebAssembly y pesos), cualquier sitio puede ofrecer generacion de imagenes apoyandose en la GPU del visitante, sin API key ni infraestructura de inferencia.
- Prototipado rapido de interfaces creativas: disenadores pueden integrar el modelo en maquetas o herramientas internas para explorar variaciones visuales a partir de prompts, con un presupuesto de descarga de unos 400 MB.
- Educacion y divulgacion sobre difusion: el flujo documentado (tokenizador, CLIP Q4, ruido gaussiano con Box-Muller, U-Net de un paso, TAESD) sirve para explicar el funcionamiento interno de un pipeline de difusion en un entorno accesible.
- Aplicaciones offline o de privacidad: al ejecutarse en el cliente, el prompt no sale del navegador, lo que encaja en escenarios donde no se desea enviar texto a un servidor externo.
- Pruebas de concepto de inferencia ONNX Runtime Web: util para evaluar el rendimiento de WebGPU y de la cuantizacion Q4/INT8 en hardware de usuario final antes de comprometerse con una arquitectura de despliegue.
- Generacion de recursos placeholder en herramientas de desarrollo: imagenes rapidas de 512 x 512 para mockups o pruebas de UI donde la fidelidad al prompt no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los activos del modelo suman unos 382 MiB, a los que se anaden los recursos JavaScript y WebAssembly y las asignaciones de buffers de ONNX Runtime Web.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, al tratarse de inferencia en el navegador sobre la GPU del visitante, con la condicion de disponer de WebGPU habilitado.
- Opciones de despliegue: ONNX Runtime Web con WebGPU; el repositorio incluye un cuaderno de Colab configurado para GPU CUDA (por ejemplo, T4) para el proceso de conversion, no para el servicio en produccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDiffuser | no disponible (activos ~382 MiB) | 77 tokens | Navegador via WebGPU, un paso | openrail++ | Hugging Face (repo y Space) |
| Stable Diffusion 1.5 | no disponible en la informacion | 77 tokens | Servidor o local con GPU, multiples pasos | openrail++ | Amplia |
| TAESD / AutoencoderTiny | no disponible en la informacion | no aplica | Decodificador ligero | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad limitada por el muestreo de un unico paso y la ausencia de guia libre de clasificador; no es comparable a un pipeline de difusion multi-paso.
- La cuantizacion Q4 e INT8 introduce perdida de fidelidad respecto al modelo base; las convoluciones INT8 se ejecutan en coma flotante, por lo que el ahorro es de almacenamiento, no de computo.
- Solo soporta prompts en ingles segun la model card.
- Los resultados no son identicos a nivel de pixel a PyTorch ni entre navegadores y GPUs distintas, incluso con semilla fija.
- Requiere un navegador con WebGPU habilitado; en equipos sin soporte la inferencia no es posible.
- Riesgo de sesgos y alucinacion visual heredado del modelo base Stable Diffusion, no evaluado en la informacion disponible.
- La licencia openrail++ impone condiciones de uso; debe revisarse antes de un uso comercial.
- El repositorio registra 0 descargas, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utkucoban/NanoDiffuser
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/utkucoban/NanoDiffuser
