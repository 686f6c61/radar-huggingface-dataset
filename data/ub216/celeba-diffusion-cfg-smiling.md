# ub216/celeba-diffusion-cfg-smiling

## Resumen

`ub216/celeba-diffusion-cfg-smiling` es un modelo de difusion DDPM de 64×64 pixeles entrenado sobre el conjunto de datos CelebA, con guiado libre de clasificador (classifier-free guidance) sobre el atributo `smiling`. Lo desarrolla el usuario ub216 y forma parte del repositorio `ub216/GenerativeModelling`, donde se documentan los resultados de difusion sobre CelebA y los ejemplos de edicion de imagen orientados a anadir sonrisa a un rostro.

El modelo resuelve dos tareas concretas: generacion incondicional de caras de 64×64 pixeles y edicion condicionada por el atributo de sonrisa, aplicando la direccion aprendida por el guiado para modificar una imagen existente. Su relevancia es principalmente didactica y de investigacion: sirve como referencia reproducible de un DDPM en espacio de pixeles con atencion y guiado por atributo, no como un generador de produccion.

La arquitectura es una U-Net en espacio de pixeles con multiplicadores de canal 1-2-4-8 y mecanismos de atencion, entrenada con 1000 pasos de difusion. El repositorio ocupa 1,5 GB e incluye pesos del modelo y de su media exponencial (EMA) junto con el YAML de configuracion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDPM (U-Net en espacio de pixeles, multiplicadores de canal 1-2-4-8, con atencion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (generacion de imagen) |
| Licencia | celeba-research-only (uso exclusivo en investigacion no comercial) |
| Formato de pesos | PyTorch `.pth` (modelo y pesos EMA) |

## Arquitectura y entrenamiento

El modelo es un DDPM (Denoising Diffusion Probabilistic Model) de 1000 pasos de difusion que opera directamente en espacio de pixeles a resolucion 64×64. El denoiser es una U-Net con multiplicadores de canal 1-2-4-8 y bloques de atencion, segun la configuracion detallada en `diffusion_cfg_smiling_config.yaml`. El entrenamiento se realizo sobre CelebA con condicionamiento por el atributo `smiling` y guiado libre de clasificador, de modo que en inferencia se puede regular la intensidad de la direccion "sonrisa" mediante la escala de guiado.

No se especifican en la informacion disponible el numero de tokens ni el numero de imagenes vistas, los hiperparametros de entrenamiento (tasa de aprendizaje, tamano de lote, pasos totales) ni si hubo tecnicas adicionales como ema decay especifico o aumentos de datos. El repositorio incluye pesos EMA, lo que sugiere que se uso media exponencial de pesos para estabilizar la inferencia.

## Capacidades

- Generacion incondicional de imagenes de rostros de 64×64 pixeles entrenadas en el dominio de CelebA.
- Edicion de imagen condicionada por atributo: modificacion de la expresion facial para anadir o reforzar una sonrisa mediante guiado libre de clasificador.
- Control de la fuerza del atributo en inferencia a traves de la escala de guiado (configurable en el codigo del repositorio).
- Integracion con el repositorio `ub216/GenerativeModelling` para evaluacion y ejemplos de edicion.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento, vision de entrada (solo genera imagenes) ni audio.

## Casos de uso

- Investigacion academica sobre difusion: reproduccion de resultados de DDPM en CelebA para comparar estrategias de guiado libre de clasificador con otros metodos de condicionamiento. Su tamano reducido y su configuracion abierta lo hacen adecuado para experimentos controlados.
- Docencia y formacion: ejemplo autocontenido de un DDPM en espacio de pixeles con atencion y guiado por atributo, util en cursos de modelos generativos por su codigo y configuracion accesibles.
- Edicion de imagen basica en investigacion: aplicar la direccion aprendida de "sonrisa" sobre imagenes de rostros del dominio CelebA para estudiar la interpretabilidad de direcciones latentes en modelos de difusion.
- Prototipado de pipelines de difusion: validar infraestructura de inferencia (carga de pesos, schedulers, escalas de guiado) antes de escalar a modelos de mayor resolucion.
- Estudio de sesgos en datos faciales: analizar como un modelo entrenado en CelebA reproduce y amplifica atributos demograficos y expresivos, dado que el dataset es conocido por sus sesgos.
- Generacion de pares de imagenes para tareas de analisis de expresion facial: crear pares "sin sonrisa / con sonrisa" de forma controlada para evaluar clasificadores de emociones en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,5 GB (incluye pesos del modelo y EMA) y la resolucion es 64×64, por lo que el modelo cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una GPU con 16 GB o mas, aunque no se especifican requisitos exactos.
- Cabe en GPU consumer: si, incluidas tarjetas de gama media como RTX 3060 o superiores; el cuello de botella es el numero de pasos de difusion (1000), no la memoria.
- Opciones de despliegue: el modelo se ejecuta a traves del codigo de `ub216/GenerativeModelling` (PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ub216/celeba-diffusion-cfg-smiling | no disponible | 64×64 pixeles | no disponible | celeba-research-only | Hugging Face |
| DDPM original (Ho et al., 2020) | no disponible | 32×32 / 256×256 | no disponible | codigo abierto | Articulo y repositorio |
| Modelos de difusion condicionados en CelebA (p. ej. con clasificador o CFG) | no disponible | 64×64 pixeles | no disponible | variable | Variable |

No se dispone de datos comparativos cuantitativos en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos heredan la restriccion de CelebA, disponible solo para investigacion no comercial. No se permite uso comercial sin autorizacion adicional.
- Dominio muy limitado: solo genera y edita rostros de 64×64 pixeles del dominio CelebA; no generaliza a otras resoluciones, dominios ni estilos.
- Sesgos conocidos: CelebA presenta sesgos demograficos y de atributos; el modelo puede reproducirlos y amplificarlos, especialmente en la direccion "sonrisa" condicionada.
- Riesgo de artefactos y alucinacion visual: como DDPM en espacio de pixeles a baja resolucion, puede producir caras distorsionadas o poco realistas, especialmente con escalas de guiado altas.
- Sin soporte de texto: no acepta prompts en lenguaje natural; el condicionamiento es exclusivamente por el atributo `smiling` y la escala de guiado.
- Requiere codigo externo: no hay pipeline de Hugging Face ni integracion directa con `transformers`/`diffusers`; la inferencia depende del repositorio `ub216/GenerativeModelling`.
- Sin datos de evaluacion publicados: no se han publicado metricas FID, IS ni comparativas cuantitativas en la informacion disponible.
- Fecha de creacion del repositorio: 2026-12-17, con actualizacion el 2026-12-17; descargas y likes en cero en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ub216/celeba-diffusion-cfg-smiling
- Repositorio de codigo: https://github.com/ub216/GenerativeModelling
- Conjunto de datos CelebA: https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html
