# ssitu/ConvRot-SVDQuant

## Resumen

ConvRot-SVDQuant es un repositorio de checkpoints cuantizados a 4 bits (W4A4, rango 64) de tres modelos de difusion texto-a-imagen: Krea 2 Raw, MOSS-Image SFT y MiniMax-H3-Image. Lo publica el usuario ssitu como trabajo no oficial, orientado a su uso en ComfyUI mediante el nodo personalizado `comfyui_convrot_svdq`. La tecnica aplicada es ConvRot-SVDQuant, una combinacion de rotaciones de hadamard/ConvRot con descomposicion SVD de bajo rango para absorber los valores atipicos que degradan la cuantizacion agresiva en modelos de difusion.

El interes practico del repositorio es la reduccion de huella de memoria: los checkpoints originales en precision completa se sustituyen por ficheros safetensors de entre 3,30 GB y 11,95 GB, lo que permite ejecutar modelos de generacion de imagen de gran tamano en GPUs de consumo con VRAM limitada. El repo completo ocupa 23,7 GB y agrupa los tres checkpoints.

No hay informacion sobre parametros totales, arquitectura interna ni datos de entrenamiento de los modelos subyacentes en la informacion proporcionada; la ficha se centra en lo que el repositorio documenta: el metodo de cuantizacion, los ficheros y los requisitos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de difusion texto-a-imagen subyacentes; cuantizacion ConvRot-SVDQuant) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A4 con ConvRot-SVDQuant, rango SVD 64 (r64) |
| Idiomas soportados | no disponible |
| Licencia | multiple-upstream-licenses (cada checkpoint hereda la licencia de su modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene modelos entrenados desde cero, sino versiones cuantizadas de tres modelos de difusion para generacion de imagen. La cuantizacion aplicada es ConvRot-SVDQuant, una variante de SVDQuant (paper arXiv:2411.05007) que combina rotaciones ortogonales con una descomposicion SVD de rango 64 para aislar los canales con valores atipicos y mantener la precision en activaciones y pesos a 4 bits (W4A4). El resultado son checkpoints INT4 que reducen el tamano respecto al modelo original en precision completa.

Los tres modelos base son Krea 2 Raw (krea/Krea-2-Raw), MOSS-Image SFT (OpenMOSS-Team/MOSS-Image-SFT) y MiniMax-H3-Image (MiniMaxAI/MiniMax-H3). No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si los modelos base usaron RLHF o DPO. La integracion se realiza mediante el nodo `comfyui_convrot_svdq`, que no requiere instalar Nunchaku, y exige ComfyUI 0.47 o superior.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) en los tres checkpoints.
- Ejecucion en ComfyUI mediante nodos de carga especificos del plugin `comfyui_convrot_svdq`.
- Cuantizacion INT4 W4A4 con rango SVD 64, pensada para reducir VRAM y tamano de descarga.
- Compatibilidad con ComfyUI 0.47 o superior sin dependencia de Nunchaku.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en GPUs de consumo: los checkpoints INT4 permiten cargar modelos de difusion de gran tamano en tarjetas con VRAM limitada, al reducir el peso de 8,42 GB (Krea 2 Raw), 3,30 GB (MOSS-Image SFT) o 11,95 GB (MiniMax-H3-Image) frente a sus versiones en precision completa.
- Flujos de trabajo en ComfyUI: el modelo se integra como nodo de carga de diffusion_models, encajando en pipelines de generacion de imagen por lotes o con ControlNet y LoRAs.
- Prototipado rapido de pipelines texto-a-imagen: al no requerir Nunchaku, simplifica la instalacion y permite iterar sobre prompts y parametros de muestreo.
- Despliegue en entornos con VRAM restringida: MOSS-Image SFT (3,30 GB) es el candidato mas ligero para pruebas en portatiles o GPUs de gama media.
- Evaluacion comparativa de cuantizacion: sirve para medir la perdida de calidad frente a los modelos base en precision completa y validar la tecnica ConvRot-SVDQuant.
- Generacion de imagenes en servidores con multiples usuarios: los checkpoints mas pequenos permiten alojar varias instancias en una misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de los checkpoints (3,30 GB, 8,42 GB y 11,95 GB) da una cota inferior del peso en memoria, a la que hay que sumar activaciones y overhead de ComfyUI.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, al menos MOSS-Image SFT (3,30 GB) y probablemente Krea 2 Raw (8,42 GB) en tarjetas de 12-16 GB; MiniMax-H3-Image (11,95 GB) requiere mas VRAM.
- Opciones de despliegue: ComfyUI 0.47 o superior con el plugin `comfyui_convrot_svdq`; no requiere Nunchaku.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano del checkpoint | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConvRot-SVDQuant Krea 2 Raw | 8,42 GB | INT4 W4A4 r64 | Krea 2 Community License | Hugging Face (ssitu) |
| ConvRot-SVDQuant MOSS-Image SFT | 3,30 GB | INT4 W4A4 r64 | Apache 2.0 | Hugging Face (ssitu) |
| ConvRot-SVDQuant MiniMax-H3-Image | 11,95 GB | INT4 W4A4 r64 | MiniMax H3 Community License | Hugging Face (ssitu) |

Los tres checkpoints son cuantizaciones del mismo metodo sobre modelos base distintos; no se dispone de datos de rendimiento para comparar con alternativas como Nunchaku u otras cuantizaciones INT4.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir perdida de calidad frente a los modelos base en precision completa; no se documentan metricas de degradacion.
- Licencias heterogeneas: Krea 2 Raw tiene restricciones de uso comercial y salvaguardas obligatorias; MiniMax-H3-Image excluye de su territorio aplicable a la UE, Reino Unido, Republica de Corea y Estados Unidos; MOSS-Image SFT es Apache 2.0.
- Es un trabajo no oficial del autor ssitu, no respaldado por los autores de los modelos base.
- Requiere ComfyUI 0.47 o superior y el plugin `comfyui_convrot_svdq`; no es un checkpoint autonomo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ssitu/ConvRot-SVDQuant
- Plugin ComfyUI: https://github.com/ssitu/comfyui_convrot_svdq
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- diffuse-compressor: https://github.com/rootonchair/diffuse-compressor
- Politica de uso Krea 2: https://www.krea.ai/krea-2-use-policy
