# soumickmj/MIRTO-MAD-AD

## Resumen
MIRTO-MAD-AD es un modelo de difusion enmascarada (masked diffusion) orientado a la deteccion no supervisada de anomalias en resonancia magnetica cerebral. Lo publica soumickmj como parte del proyecto MIRTO, que agrupa metodos de deteccion de anomalias en imagenes medicas. El modelo no genera una mascara a partir de datos etiquetados: restaura el codigo latente de cada corte y construye el mapa de anomalia como la diferencia entre el codigo antes y despues de la restauracion.

El desarrollo del metodo corresponde a Beizaee et al. (IPMI 2025, arXiv:2502.16943); estas pesos han sido entrenados por el autor del repositorio para integrarse en el pipeline MIRTO. Para cada exploracion devuelve un mapa de anomalia, una segmentacion y una decision verdadero/falso tanto por corte como por volumen. Incluye 257.735.941 parametros en un unico archivo `model.safetensors` de 1031 MB y depende del modelo auxiliar `vae_medical_kl_f8` de MIRTO para codificar y decodificar el espacio latente.

Su relevancia es acotada pero concreta: la deteccion de anomalias cerebrales sin supervisar es dificil de entrenar porque las anomalias son raras y heterogeneas. Un enfoque de restauracion en espacio latente permite detectar desviaciones sin necesitar cientos de miles de ejemplos enfermos, y el modelo se ofrece como paso intermedio en un pipeline reproducible (MIRTO) con requisitos de entrada bien definidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion enmascarada sobre espacio latente (VAE `vae_medical_kl_f8`) |
| Parametros totales | 257.735.941 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa cortes por separado; solo los 70 % centrales) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de vision medica, sin modalidad de texto) |
| Licencia | CC BY-SA 4.0 (pesos); licencia del codigo de los autores no declarada |
| Formato de pesos | safetensors (`model.safetensors`, 1031 MB) |

## Arquitectura y entrenamiento
El metodo MAD-AD se basa en difusion enmascarada: un modelo de difusion restaura el codigo latente de cada corte de imagen, en lugar de reconstruir la imagen directamente. El mapa de anomalia es la diferencia entre el codigo latente de entrada y el reconstruido tras el proceso de restauracion. La entrada pasa por un VAE medico (`vae_medical_kl_f8`, alojado en MIRTO-backbones) que proyecta la imagen al espacio latente donde opera el modelo.

Datos de entrenamiento: imagenes T2 cerebrales del dataset IXI, con adquisiciones de 1.5 T (subconjunto Guys), sin lesionales etiquetadas (aprendizaje no supervisado). Solo se usan los 70 % centrales de los cortes, lo que implica descartar las rodajas cerca de los extremos superior e inferior del volumen. El ruido del proceso de difusion es determinista mediante semilla, de modo que una misma exploracion produce el mismo mapa en un mismo tipo de dispositivo (los resultados en CPU y GPU pueden diferir). No hay datos publicados de numero de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades
- Deteccion de anomalias en MRI cerebral de forma no supervisada, devolviendo mapa de anomalia por pixel o voxel.
- Segmentacion binaria de regiones anomalas.
- Clasificacion por corte y por volumen (salida verdadero/falso).
- Entrada reestricta: T2 ponderada, con skull-stripping (extraccion de craneo) y reorientada al espacio SRI24. MIRTO se encarga de preparar las exploraciones crudas.
- Reproducibilidad determinista con semilla en el mismo tipo de dispositivo.
- Integracion con el pipeline MIRTO mediante comandos `mirto infer --method madad` y pesos auxiliares.
- No dispone de capacidades multimodales, de tool calling ni de agentes.

## Casos de uso
- Investigacion en deteccion de anomalias cerebrales: sirve para comparar metodos sobre el benchmark IXI o sobre cohortes T2 reutilizando el pipeline MIRTO, con una metrica consistente y reproducible por corte y por volumen.
- Generacion de mapas de calibracion para radiologos: los mapas de diferencia en espacio latente permiten priorizar cortes sospechosos en una revision manual posterior, acotando la revision a los cortes centrales (70 %) donde el modelo tiene cobertura.
- Control de calidad en estudios longitudinales: comparar exploraciones T2 de un mismo sujeto para detectar cambios atipicos respecto al rango de normalidad aprendido en IXI.
- Filtrado previo en investigacion de cohortes: usar la decision verdadero/falso por volumen para descartar estudios claramente normales y concentrar la anotacion experta en los candidatos positivos.
- Reproducibilidad experimental: la salida determinista (semilla) permite que otros grupos verifiquen resultados, siempre que usen el mismo tipo de dispositivo y la misma version del VAE auxiliar.
- Demostraciones de aplicacion de difusion enmascarada a imagenes medicas: ejemplo didactico de como una restauracion en espacio latente produce una senal de anomalia utilizable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion del proyecto MIRTO (`docs/results.md`) para los resultados, pero no aparecen cifras concretas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1-2 GB en float32 para los 257.7 M de parametros, mas la memoria del VAE auxiliar y los mapas de activacion. No hay cifras publicadas.
- GPU recomendada: cualquiera con >= 4 GB de VRAM. El modelo tambien corre en CPU, aunque la model card advierte de que los resultados pueden diferir entre CPU y GPU por la semilla y el proceso de ruido.
- Cabe en GPU de consumo (GTX 1660, RTX 3060 y superiores); es un modelo de tamano pequeno para inferencia.
- Opciones de despliegue: el pipeline oficial de MIRTO (`mirto infer --method madad`) o la imagen de contenedor `MIRTO-containers`, que incluye el modelo y el VAE `vae_medical_kl_f8`. No hay variantes GGUF publicadas, por lo que llama.cpp/Ollama no se aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-MAD-AD (este) | 257.7 M | T2 cerebral, SRI24, 70 % corte central | Difusion enmascarada en latente | CC BY-SA 4.0 (pesos) | Hugging Face (soumickmj/MIRTO-MAD-AD) |
| MAD-AD oficial (Beizaee et al.) | no disponible | T2 cerebral | Difusion enmascarada en latente | no declarada | github.com/farzad-bz/MAD-AD |
| vae_medical_kl_f8 (VAE auxiliar MIRTO) | no disponible | MRI volumetrico | VAE canonico de MIRTO (KL, 8x) | no disponible | Hugging Face (soumickmj/MIRTO-backbones) |

No se dispone de datos comparativos de rendimiento frente a estos u otros metodos en la informacion proporcionada.

## Limitaciones y advertencias
- Uso exclusivo en investigacion; la model card indica explicitamente "research use only".
- La licencia CC BY-SA 4.0 obliga a compartir derivados bajo la misma licencia y exige atribucion, lo que puede ser incompatible con uso comercial propietario.
- La licencia del codigo de los autores originales no esta declarada, lo que anade incertidumbre legal si se reutiliza su implementacion.
- Entrada muy restringida: solo MRI T2, con skull-stripping y en espacio SRI24; otras modalidades (T1, FLAIR, difusion) o escaneos sin preprocesar no son validos.
- Solo analiza el 70 % central de los cortes: anomalias en los extremos superior e inferior no se detectan.
- Entrenado con IXI (1.5 T, subconjunto Guys): el rendimiento en 3 T, otras poblaciones o escaneres con artefactos puede degradarse.
- La reproducibilidad depende del dispositivo; CPU y GPU pueden dar mapas distintos, lo que complica la comparacion entre centros.
- Riesgo de alucinacion en sentido estadistico: falsos positivos en tejido normal y sensibilidad reducida en anomalias sutiles o pequenas.
- Requiere el VAE `vae_medical_kl_f8`: cambios de version en el VAE pueden alterar los mapas de anomalia.
- No hay datos publicados de benchmarks en la informacion disponible para validar rendimiento frente a otras herramientas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-MAD-AD
- Repositorio de codigo del proyecto MIRTO: https://github.com/soumickmj/MIRTO
- Resultados del proyecto: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper MAD-AD (IPMI 2025): https://arxiv.org/abs/2502.16943
- Codigo original del metodo MAD-AD: https://github.com/farzad-bz/MAD-AD
- Contenedores de MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Backbones (VAE `vae_medical_kl_f8`): https://huggingface.co/soumickmj/MIRTO-backbones
