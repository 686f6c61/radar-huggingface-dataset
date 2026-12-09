# txz32102/spen-mri-diffusion-priors

## Resumen

Spen-mri-diffusion-priors es una coleccion de tres checkpoints de un modelo de difusion empleado como prior de magnitud para la reconstruccion de imagenes de resonancia magnetica (MRI) con codificacion espacio-temporal (SPEN, *spatiotemporal encoding*). Lo publica el usuario txz32102 en Hugging Face y acompana al articulo *Diffusion-Regularized Inversion with Phase Calibration for SPEN MRI* de Hongkang Chu, Xinjie Liu, Gang Chen, Chaoyang Liu, Lucio Frydman y Qingjia Bao. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un denoiser congelado que se integra en un pipeline de inversion regularizada para estimar la magnitud de la imagen mientras la fase se calibra a partir de las medidas complejas.

El interes tecnico esta en que la red no se usa de forma autonoma, sino como regularizador dentro de un esquema de consistencia de datos basado en el modelo de codificacion SPEN. Los tres checkpoints son instantaneas EMA de 30.000 pasos de un mismo U-Net EDM de 14,4 millones de parametros con atencion en el cuello de botella, diferenciandose por el dominio de entrenamiento: simulacion, roedores adquiridos y fantomas/frutas. El repositorio ocupa 0,2 GB y los pesos se distribuyen en formato SafeTensors.

Es relevante para investigadores en reconstruccion de imagen medica porque combina difusion como prior aprendido con un modelo fisico explicito de adquisicion, y porque publica codigo de reconstruccion, manifiestos de entrenamiento y hashes de verificacion. La licencia no esta declarada y el autor remite a los autores del estudio para condiciones de reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net EDM con atencion en el cuello de botella (denoiser de difusion) |
| Parametros totales | 14,4 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible (el autor remite a los autores del estudio para condiciones de reutilizacion) |
| Formato de pesos | SafeTensors (tres checkpoints: simulation, rodent, phantom) |

## Arquitectura y entrenamiento

El modelo es un U-Net EDM de 14,4 millones de parametros con atencion en el cuello de botella, entrenado como denoiser de difusion. En el pipeline de reconstruccion el denoiser permanece congelado y actua como prior de magnitud; la fase se estima a partir de las medidas complejas y la consistencia de datos se impone mediante el modelo de codificacion SPEN. Los tres checkpoints son instantaneas EMA de 30.000 pasos y comparten un preentrenamiento de 5.000 pasos sobre magnitudes de rata.

Los datos de entrenamiento son distintos por checkpoint. Los checkpoints de simulacion y roedor son instantaneas separadas entrenadas sobre las mismas 18.037 vistas preparadas procedentes de 219 roedores. El checkpoint de fantoma se entrena sobre 73.728 magnitudes generadas de frutas y figuras geometricas. Las fuentes de entrenamiento incluyen los conjuntos CAMRI rat MRI (OpenNeuro ds002870), CAMRI mouse MRI (OpenNeuro ds002868), C58 mouse MRI (OpenNeuro ds005236) y longitudinal C57BL6J mouse MRI (OpenNeuro ds006663). Cada archivo SafeTensors conserva todos los tensores EMA archivados e incluye la configuracion del constructor; los hashes del archivo original, de los manifiestos de entrenamiento y de los ficheros de release se registran en checkpoints.json. No se documentan en la informacion disponible tecnicas de RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Estimacion de magnitud de imagen MRI como paso de denoising dentro de un esquema de difusion.
- Regularizacion aprendida en reconstruccion SPEN con consistencia de datos basada en el modelo de codificacion.
- Tres dominios especializados: simulacion SPEN, roedores adquiridos y fantomas/frutas.
- Integracion en pipelines de inversion con calibracion de fase a partir de medidas complejas.
- Reproducibilidad: pesos con configuracion de constructor embebida, hashes de verificacion y manifiestos de entrenamiento.
- Ejecucion en GPU mediante el codigo de reconstruccion publicado (opcion `--device cuda:0`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades de vision general, audio ni modos de razonamiento explicito.

## Casos de uso

- Reconstruccion retrospectiva de estudios SPEN simulados: usando el checkpoint simulation y las observaciones emparejadas del dataset spen-mri-simulation, se reproduce el benchmark de 30 casos con el comando `python reconstruct.py --case simulation_03 --device cuda:0`.
- Reconstruccion de adquisiciones en roedores: el checkpoint rodent se emplea para reconstruir datos adquiridos de raton, donde el prior de magnitud aporta regularizacion sobre las vistas preparadas.
- Reconstruccion de fantomas y frutas: el checkpoint phantom se usa en experimentos controlados con geometrias conocidas, util para validar el pipeline antes de pasar a muestras biologicas.
- Validacion de metodos de calibracion de fase: el modelo permite aislar el efecto del prior de magnitud frente al modulo de estimacion de fase en estudios comparativos.
- Reproduccion de resultados publicados: con fetch_artifacts.py y reconstruct.py se regeneran las metricas del articulo (PSNR, SSIM, NRMSE) para verificacion por terceros.
- Desarrollo de pipelines de reconstruccion acelerada: sirve como componente de referencia para integrar priors de difusion en esquemas de inversion con modelo fisico de adquisicion.
- Formacion y docencia en imagen medica: el tamano reducido (14,4 M de parametros) y los tres dominios permiten experimentar con reconstruccion regularizada por difusion en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados del benchmark de simulacion retrospectiva sobre 15 ratones, segun la model card:

| Metrica | Valor |
|---|---|
| PSNR | 35,12 ± 0,83 dB |
| SSIM | 0,8504 ± 0,1159 |
| NRMSE | 0,0672 ± 0,0124 |

El dataset de simulacion proporciona las 30 puntuaciones por caso y las entradas del estudio. No se han publicado en la informacion disponible resultados comparativos frente a otros metodos ni benchmarks adicionales para los checkpoints rodent y phantom.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 14,4 millones de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer actual, aunque el consumo real depende de la resolucion de las imagenes y del pipeline de reconstruccion.
- GPU recomendadas: el quickstart usa `cuda:0`; por tamano del modelo, tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes, pero no se documentan requisitos minimos.
- Cabe en GPU consumer: si, por el reducido numero de parametros; no se especifican modelos concretos ni minimos de memoria.
- Opciones de despliegue: el codigo de reconstruccion del repositorio GitHub (PyTorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros priors de difusion para MRI ni con metodos alternativos de reconstruccion SPEN.

## Limitaciones y advertencias

- Licencia no declarada: el autor remite a los autores del estudio para condiciones de reutilizacion, por lo que el uso comercial no esta autorizado de forma explicita.
- Modelo de dominio especifico: entrenado sobre magnitudes de roedores y fantomas; no hay evidencia de generalizacion a otros dominios anatomicos o a MRI humano.
- Dependencia del pipeline: el denoiser solo tiene sentido dentro del esquema de inversion con calibracion de fase y consistencia SPEN; usarlo fuera de ese contexto carece de garantias.
- Riesgo de alucinacion: como prior generativo, puede introducir estructuras plausibles no presentes en los datos; la consistencia de datos del pipeline mitiga pero no elimina este riesgo.
- Sesgos de los datos de entrenamiento: los conjuntos OpenNeuro empleados corresponden a cepas y protocolos concretos de roedores, lo que puede sesgar la reconstruccion hacia esas condiciones.
- Sin soporte multilingue ni de texto: no es aplicable a tareas de lenguaje, tool calling ni agentes.
- Benchmarks limitados: las metricas publicadas corresponden solo al escenario de simulacion; no hay resultados para los checkpoints rodent y phantom en la informacion disponible.
- Fecha de creacion del repositorio posterior a la actual (2026-12-09): conviene verificar la integridad y vigencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/txz32102/spen-mri-diffusion-priors
- Dataset de simulacion: https://huggingface.co/datasets/txz32102/spen-mri-simulation
- Codigo de reconstruccion y quickstart: https://github.com/MVChem/spen-mri-reconstruction
- CAMRI rat MRI: https://openneuro.org/datasets/ds002870
- CAMRI mouse MRI: https://openneuro.org/datasets/ds002868
- C58 mouse MRI: https://openneuro.org/datasets/ds005236
- Longitudinal C57BL6J mouse MRI: https://openneuro.org/datasets/ds006663
