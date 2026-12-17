# TheTinyIntelLab/opal-norman

## Resumen

Opal Norman es un checkpoint de referencia especifico de fuente publicado por TheTinyIntelLab para predecir respuestas de expresion genica en el ensayo Norman K562 CRISPRa. No es un modelo de lenguaje: es un kernel residual historico que combina efectos medidos de perturbaciones unicas con una correccion simetrica ajustada para pares, y devuelve un vector de efecto de expresion en el orden de genes almacenado.

El modelo esta disenado para consultas de perturbaciones geneticas dentro del contexto exacto `K562/CRISPRa/Norman2019`, usando simbolos de gen soportados y una escala log2 definida por el checkpoint. Rechaza intervenciones desconocidas, pares con el mismo objetivo y ordenes de genes que no coincidan con los almacenados.

Su relevancia es metodologica y de reproducibilidad: distribuye un artefacto de referencia con hashes verificados, orden de genes fijo y simetria de pares comprobada, sin reentrenamiento ni seleccion de hiperparametros durante la instalacion o la inferencia. El repositorio no incluye pesos de un transformer ni datos de celulas individuales en bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel residual especifico de fuente (efectos unicos medidos mas correccion simetrica de pares); no es un transformer |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo biologico, no linguistico) |
| Licencia | CC BY 4.0 para modelo y contenido de referencia; runtime Opal v1.0.3 y scripts del repo bajo GPL-3.0-only |
| Formato de pesos | Checkpoints con cargadores personalizados de Opal; no compatible con `transformers.AutoModel` |

Datos adicionales del repositorio: ID `TheTinyIntelLab/opal-norman`, tamano del repo 0.0 GB, 0 descargas, 1 like, creado el 2026-11-13 y actualizado el 2026-12-05. Contexto soportado: `K562/CRISPRa/Norman2019`. Escala de efectos: log2 del checkpoint.

## Arquitectura y entrenamiento

El modelo combina referencias locales de perturbaciones unicas medidas con un modelo residual ajustado para corregir pares de forma simetrica. La salida es un vector de efecto de expresion en la media poblacional, expresado en el orden de genes almacenado en el manifiesto original. No se trata de una red neuronal profunda ni de un modelo generativo: es un kernel residual especifico de fuente.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, porque no es un modelo de lenguaje. El ajuste se realizo a partir de la coleccion scPerturb v1.1 (registro Zenodo 7278143, archivo `NormanWeissman2019_filtered.h5ad`), agregando celulas retenidas en medias poblacionales emparejadas y ajustando el modelo residual. El repositorio no incluye el dataset de celulas individuales en bruto. El manifiesto original registra el contexto soportado, las identidades de pares de entrenamiento y benchmark, el orden de genes y los hashes de archivo.

## Capacidades

- Prediccion de efectos de expresion para perturbaciones unicas y pares dentro del contexto `K562/CRISPRa/Norman2019`.
- Combinacion de efectos unicos medidos con correccion simetrica para pares.
- Salida de vector de efecto de expresion en media poblacional y en orden de genes fijo.
- Rechazo explicito de intervenciones desconocidas, pares con el mismo objetivo y ordenes de genes no coincidentes.
- Verificacion de simetria de pares y salidas finitas mediante el script de ejemplo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No soporta capacidades multilingues.

## Casos de uso

- Analisis de interacciones geneticas en K562 con CRISPRa: el modelo permite consultar pares de genes soportados y obtener un vector de efecto de expresion en log2 para comparar con mediciones experimentales dentro del mismo contexto.
- Validacion de pipelines de perturbacion-respuesta: al fijar orden de genes, simetria de pares y hashes verificados, sirve como referencia reproducible para comprobar que una implementacion de inferencia produce salidas coherentes.
- Control de calidad de integraciones de Opal: el script `example.py` ejecuta una consulta soportada y verifica simetria y finitud, util como smoke test en entornos de investigacion.
- Reproduccion de resultados historicos: al tratarse de un checkpoint de referencia especifico de fuente, permite reproducir comparaciones de composicion de expresion retenidas en la publicacion asociada.
- Estudio de correcciones residuales en pares: el componente simetrico ajustado permite analizar cuanto se desvia un par de la suma de efectos unicos medidos en el mismo ensayo.
- Docencia y formacion en biologia computacional: sirve para ilustrar el flujo completo de un modelo de respuesta a perturbaciones con alcance acotado, manifiesto de procedencia y limitaciones explicitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card esta vacio. El autor indica que las comprobaciones de empaquetado verifican hashes originales, inferencia correcta, salidas finitas, orden de genes de salida y simetria de pares, pero no constituyen una evaluacion biologica nueva. El benchmark de crecimiento de seis tareas pertenece a otro endpoint y no debe atribuirse a este checkpoint de expresion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo de inicio rapido usa Torch CPU (`torch==2.9.1` con indice CPU), lo que sugiere que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no especificada; el flujo documentado es CPU.
- Opciones de despliegue: cargadores personalizados de Opal v1.0.3 instalados desde wheel fijado por SHA-256 en `requirements.txt`; no usa `transformers.AutoModel`, por lo que no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Entorno verificado: Python 3.11-3.14; la verificacion local uso Python 3.14.0.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (kernels residuales de respuesta a perturbaciones en el ensayo Norman K562 CRISPRa) en la informacion disponible.

## Limitaciones y advertencias

- Los efectos son medias poblacionales; no reproducen distribuciones a nivel de celula ni identifican mecanismos moleculares causales.
- Requiere referencias unicas locales medidas de la fuente; no es un predictor general de intervenciones en frio ni de contextos arbitrarios.
- Los diagnosticos de fiabilidad e incertidumbre son exploratorios y no ofrecen garantia calibrada de cobertura biologica.
- No existe validacion para uso clinico, ni afirmacion de descubrimiento biologico, ni superioridad frente al estado del arte.
- El autor declara resultados negativos retenidos en comparaciones de composicion de expresion frente a referencias simples seleccionadas, transferencia externa congelada fallida y criterios de promocion fallidos.
- Las comprobaciones de empaquetado no establecen precision en un estudio nuevo.
- Restricciones de licencia: modelo y contenido de referencia bajo CC BY 4.0 con atribucion; runtime Opal v1.0.3, ejemplo y verificador de checksums bajo GPL-3.0-only. Hay que citar scPerturb y Norman et al. (2019).
- No se incluye el dataset de celulas individuales en bruto; el repositorio solo distribuye el checkpoint y el contenido de referencia adaptado.

## Enlaces

- Hugging Face: https://huggingface.co/TheTinyIntelLab/opal-norman
- Repositorio de codigo (v1.0.3): https://github.com/TheTinyIntelLab/opal/tree/v1.0.3
- Release v1.0.3: https://github.com/TheTinyIntelLab/opal/releases/tag/v1.0.3
- Preprint: https://github.com/TheTinyIntelLab/opal/blob/v1.0.3/paper/main.pdf
- Hallazgos de investigacion: https://github.com/TheTinyIntelLab/opal/blob/v1.0.3/docs/research.md
- Laboratorio: https://thetinyintelligencelab.vercel.app/
- Dataset scPerturb v1.1 (Zenodo): https://zenodo.org/records/7278143
- Estudio original Norman et al., Science (2019): https://doi.org/10.1126/science.aax4438
