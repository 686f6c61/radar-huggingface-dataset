# ty-woo-dev/flow-state-backends

## Resumen

`ty-woo-dev/flow-state-backends` no es un modelo de IA en sentido estricto, sino un repositorio de paquetes de backends de inferencia para la aplicacion de escritorio Flow State AI Studio. Su funcion es instalar y configurar los runtimes necesarios para ejecutar modelos de generacion de imagenes (text-to-image) en Windows x64 con GPU NVIDIA, incluyendo la deteccion de pesos safetensors, la gestion de carpetas compartidas de modelos y la verificacion de firmas del catalogo.

El repositorio cubre varios backends: MOSS 1.2.0, Qwen Image 2.1, MiniMax H3 Image, FLUX.2 Klein 9B, FLUX.3 Klein, Z-Image Turbo, FIBO 2 Edit Turbo e Ideogram 4.6. Cada backend define rutas concretas para `diffusion_models`, `text_encoders` y `vae`, junto con el numero de pasos de muestreo recomendado (entre 4 y 16) y el uso de CFG 1. El repo ocupa 0,6 GB, pero los pesos de los modelos se distribuyen por separado.

Su relevancia es practica: actua como capa de integracion entre Studio y los modelos de difusion subyacentes, verificando la arquitectura del checkpoint antes de ofrecerlo al usuario y compartiendo un runtime fijado (PyTorch, ComfyUI y dependencias) entre paquetes. No aporta arquitectura propia ni pesos; la calidad de salida depende del modelo subyacente instalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de backends de inferencia para modelos de difusion text-to-image (arquitecturas subyacentes diversas segun backend) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como especificacion propia; los backends referencian pesos FP16, BF16, FP8, INT8 e INT4 (por ejemplo `qwen3vl_32b_minimax_h3_int4_convrot.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena modelos. Contiene codigo de backend y especificaciones de dependencias que configuran un runtime compartido sobre Windows x64 con drivers compatibles con CUDA 13. La primera instalacion requiere conexion a internet y varios GB de espacio libre para Python, PyTorch y las librerias fijadas de ComfyUI. No hace falta un servidor en ejecucion ni una instalacion previa de ComfyUI.

La logica de descubrimiento de modelos busca directorios `diffusion_models`, `text_encoders`, `vae` y `loras` dentro de una carpeta compartida o de una raiz configurada por separado. Studio verifica la arquitectura del checkpoint antes de exponerlo, y si falta un nombre de archivo puede recurrir a una coincidencia unica con el diseno de tensores del paquete. Para variantes multiples se usa el nombre de archivo documentado. Los modelos subyacentes citados incluyen codificadores de texto Qwen 3.5 9B, Qwen3VL 4B, Qwen3VL 8B y Qwen3VL 32B, ademas de VAE como `flux2-vae.safetensors` y `flux_vae.safetensors`.

## Capacidades

- Generacion de imagenes a partir de texto en los backends MOSS 1.2.0, Qwen Image 2.1, MiniMax H3 Image, FLUX.2 Klein 9B, FLUX.3 Klein, Z-Image Turbo e Ideogram 4.6.
- Edicion de imagen con una imagen de referencia y una instruccion de edicion en FIBO 2 Edit Turbo.
- Deteccion automatica de arquitectura de checkpoint y validacion antes de habilitar el backend.
- Verificacion de firma de catalogo y checksum ZIP durante la instalacion.
- Gestion de LoRA mediante el selector existente, que soporta las raices activas y filtros por familia.
- Configuracion de pasos de muestreo por backend: 4 pasos en FLUX.2 Klein 9B y FIBO 2 Edit Turbo, 8 en Z-Image Turbo, 12 en Ideogram 4.6 y 16 en FLUX.3 Klein.
- Restricciones de dimensiones: multiplos de 32 para Ideogram y multiplos de 16 para el resto.
- No soporta edicion ni imagenes de referencia en Qwen Image 2.1, MiniMax H3 Image ni en el resto de backends salvo FIBO 2 Edit Turbo.
- Excluye checkpoints MOSS cuantizados, video H3 y checkpoints NVFP4.
- Requiere usar CFG 1 en los paquetes de la version 1.1.0.

## Casos de uso

- Instalacion de un entorno de generacion de imagenes en estaciones de trabajo Windows con GPU NVIDIA: el paquete instala el runtime y las dependencias fijadas sin requerir ComfyUI preinstalado.
- Seleccion de multiples modelos de difusion desde una carpeta compartida: el descubrimiento de `diffusion_models`, `text_encoders`, `vae` y `loras` permite cambiar de modelo sin reconfigurar cada backend.
- Generacion rapida de imagenes con FLUX.2 Klein 9B o FIBO 2 Edit Turbo: 4 pasos de muestreo y CFG 1 reducen el coste por imagen en escenarios de iteracion rapida.
- Edicion de imagenes con instrucciones en lenguaje natural: FIBO 2 Edit Turbo acepta una imagen de referencia y una instruccion de edicion, adecuado para retoques controlados.
- Generacion con calidad prioritaria usando Ideogram 4.6 o FLUX.3 Klein: 12 y 16 pasos respectivamente, con dimensiones multiples de 32 o 16, orientados a salidas finales.
- Mezcla de estilos con LoRA: el selector de LoRA integrado permite aplicar adaptadores sobre los backends que los soportan.
- Despliegue local en escritorio con privacidad de datos: todo el pipeline se ejecuta en la maquina del usuario con GPU NVIDIA, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con drivers compatibles con CUDA 13 en Windows x64. No se documentan requisitos para otras plataformas.
- VRAM estimada: no disponible de forma explicita. Los backends referencian modelos de hasta 32B en el codificador de texto (MiniMax H3 con `qwen3vl_32b_minimax_h3_int4_convrot.safetensors`) y checkpoints de difusion en FP16/BF16, FP8, INT8 e INT4, lo que implica requisitos variables y en general elevados.
- GPU recomendadas: no disponibles. El material solo especifica NVIDIA con CUDA 13; no cita modelos concretos como A100, H100 o RTX 4090.
- Aptitud para GPU de consumo: no disponible.
- Opciones de despliegue: Flow State AI Studio con paquetes de backend instalados desde el catalogo; runtime basado en PyTorch y librerias fijadas de ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica el numero de pasos de muestreo por backend (4 a 16) y CFG 1.
- Espacio en disco: varios GB libres para el runtime en la primera instalacion; los pesos se almacenan aparte. El repo ocupa 0,6 GB.

## Comparativa con modelos similares

No disponible. El repositorio es una capa de backends de inferencia y no un modelo comparable con otros modelos de difusion; las alternativas dependen del modelo subyacente elegido (FLUX, Qwen Image, MiniMax H3, Ideogram, entre otros), cuyos datos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: no aporta pesos ni arquitectura propia, y la calidad de salida depende del checkpoint subyacente que instale el usuario.
- Exclusivo para Windows x64 con GPU NVIDIA y CUDA 13; no hay soporte documentado para Linux, macOS ni aceleradores alternativos.
- La licencia del repositorio no esta disponible, y el propio README advierte de que las librerias y modelos upstream conservan sus propias licencias; conviene revisarlas antes de uso comercial.
- La instalacion exige conexion a internet y verifica firma de catalogo y checksum; el autor recomienda instalar solo codigo de editores de confianza.
- Exclusiones explicitas: checkpoints MOSS cuantizados, imagen editing en MOSS, Qwen Image 2.1 y MiniMax H3 Image, video H3, checkpoints NVFP4 y edicion o imagenes de referencia fuera de FIBO 2 Edit Turbo.
- Requiere dimensiones multiplo de 32 en Ideogram y multiplo de 16 en el resto, y CFG 1 en los paquetes de la version 1.1.0.
- El descubrimiento de modelos no certifica calidad de salida ni elige ajustes de muestreo personalizados para fine-tunes.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; dependera del modelo subyacente y de los prompts.
- Datos de benchmarks, idiomas y requisitos de VRAM no publicados, lo que dificulta la evaluacion previa en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ty-woo-dev/flow-state-backends
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
