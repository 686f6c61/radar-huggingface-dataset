# soumickmj/MIRTO-MAD-AD

## Resumen

MIRTO-MAD-AD es el conjunto de pesos del metodo MAD-AD (Masked Diffusion for Unsupervised Brain Anomaly Detection) entrenado por el autor del repositorio, soumickmj, para integrarse en el framework MIRTO. El modelo realiza segmentacion de anomalias en resonancia magnetica cerebral: un modelo de difusion enmascarado restaura el codigo latente de cada corte y el mapa de anomalia se obtiene como la diferencia entre el codigo original y el reconstruido. No es un modelo de lenguaje, sino un modelo de vision medica con unos 257,7 millones de parametros y un unico fichero de pesos safetensors de 1031 MB.

Su relevancia radica en que permite detectar anomalias cerebrales sin supervision, es decir, sin necesidad de ejemplos etiquetados de patologia, lo que es especialmente util en entornos clinicos donde las anomalias son raras y heterogeneas. El modelo trabaja sobre imagenes T2 ponderadas, con craneo eliminado y en el espacio SRI24, y se apoya en el backbone latente vae_medical_kl_f8 del proyecto MIRTO.

Es importante senalar que se trata de un modelo de investigacion: la propia model card advierte de que no es un dispositivo medico y no debe usarse para diagnostico ni decisiones terapeuticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion enmascarado sobre codigo latente (VAE medical_kl_f8) |
| Parametros totales | 257.735.941 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen; procesa cortes de RM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | CC BY-SA 4.0 (pesos); el codigo de los autores no declara licencia |
| Formato de pesos | safetensors (model.safetensors, 1031 MB) |

## Arquitectura y entrenamiento

MAD-AD es un metodo de deteccion no supervisada de anomalias basado en difusion enmascarada. Cada corte de la RM se codifica en un espacio latente mediante el backbone VAE (vae_medical_kl_f8), y un modelo de difusion enmascarado reconstruye el codigo latente del corte. El mapa de anomalia resulta de la diferencia entre el codigo latente original y el restaurado: las regiones que el modelo no consigue reconstruir correctamente se interpretan como anomalas. El modelo procesa unicamente el 70 % central de los cortes.

Los pesos proporcionados han sido entrenados por soumickmj sobre el dataset IXI, con imagenes T2 ponderadas y una intensidad de campo de 1,5 T (sitio Guys). El metodo original se describe en Beizaee et al., "MAD-AD: Masked Diffusion for Unsupervised Brain Anomaly Detection" (IPMI 2025, arXiv:2502.16943), y su integracion en MIRTO en arXiv:2610.02136. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o pasos de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de ajuste adicionales.

La inferencia es reproducible en la misma clase de dispositivo porque el ruido de la difusion usa una semilla fija; los resultados en CPU y GPU pueden diferir.

## Capacidades

- Segmentacion de anomalias cerebrales no supervisada en RM T2 ponderada.
- Generacion de mapas de anomalia por corte a partir de la diferencia entre codigo latente original y reconstruido.
- Procesamiento de imagenes con craneo eliminado en el espacio SRI24 (MIRTO prepara las scans crudas).
- Inferencia determinista en un mismo tipo de dispositivo gracias al ruido con semilla fija.
- Integracion con el framework MIRTO mediante CLI (mirto weights fetch, mirto infer) y contenedor Docker.
- No soporta tool calling, agentes, capacidades multilingues ni modos de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en deteccion de anomalias cerebrales: el modelo permite obtener mapas de anomalia sin etiquetas de patologia, lo que facilita estudios retrospectivos sobre cohortes de RM T2 en las que no existe anotacion experta.
- Generacion de candidatos para revision radiologica: los mapas de diferencia entre latente original y reconstruido pueden usarse como senal de apoyo para priorizar cortes que un radiologo deberia revisar, siempre en contexto de investigacion y no de diagnostico.
- Validacion de pipelines de preprocesado: al requerir imagenes T2 con craneo eliminado en espacio SRI24, el modelo sirve para comprobar que el pipeline de MIRTO produce entradas coherentes antes de lanzar experimentos mayores.
- Benchmarking de metodos no supervisados: al ser reproducible con semilla fija, permite comparar de forma consistente frente a otros metodos de deteccion de anomalias implementados en MIRTO.
- Reproduccion de articulos: los pesos permiten reproducir los resultados de MAD-AD descritos en el paper de IPMI 2025 sin reentrenar el modelo.
- Educacion y formacion: el contenedor de MIRTO con estos pesos sirve para demostrar en entornos academicos como funciona un pipeline de difusion enmascarada aplicado a imagen medica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 257,7 millones de parametros en safetensors (1031 MB en fp32) se puede estimar un consumo de alrededor de 1-2 GB en fp32 y menos en fp16, aunque la informacion proporcionada no confirma estas cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo puede ejecutarse tanto en CPU como en GPU segun la model card, con posibles diferencias en el resultado.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del fichero de pesos (1031 MB), aunque no se especifica.
- Opciones de despliegue: CLI de MIRTO (mirto weights fetch, mirto upstream fetch, mirto infer) y contenedor Docker (soumickmj/MIRTO-containers). Requiere tambien el backbone vae_medical_kl_f8 de soumickmj/MIRTO-backbones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de deteccion no supervisada de anomalias cerebrales con los que contrastar parametros, contexto, rendimiento o licencia. No disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no es un dispositivo medico y no debe emplearse para diagnostico ni para decisiones de tratamiento.
- Un mapa de anomalia limpio no implica un cerebro sano; la ausencia de senal no descarta patologia.
- Entrenado unicamente con RM T2 ponderada a 1,5 T del dataset IXI (sitio Guys); su comportamiento fuera de esa distribucion (otras secuencias, otros campos, otras poblaciones) no esta garantizado.
- Solo analiza el 70 % central de los cortes, por lo que las anomalias en los extremos superior e inferior pueden no detectarse.
- Requiere imagenes con craneo eliminado y en espacio SRI24; un preprocesado incorrecto invalida la salida.
- La reproducibilidad depende del tipo de dispositivo: CPU y GPU pueden producir mapas distintos.
- Licencia CC BY-SA 4.0 para los pesos, lo que impone obligaciones de atribucion y compartir igual; el codigo de los autores no declara licencia.
- Riesgo de falsos positivos y negativos inherente a la deteccion no supervisada; no se han publicado metricas en la informacion disponible.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-MAD-AD
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper MAD-AD (IPMI 2025): https://arxiv.org/abs/2502.16943
- Codigo MIRTO: https://github.com/soumickmj/MIRTO
- Codigo original de MAD-AD: https://github.com/farzad-bz/MAD-AD
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Backbone VAE: https://huggingface.co/soumickmj/MIRTO-backbones
