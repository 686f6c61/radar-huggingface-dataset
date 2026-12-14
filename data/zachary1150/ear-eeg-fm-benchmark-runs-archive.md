# Zachary1150/ear-eeg-fm-benchmark-runs-archive

## Resumen

Este repositorio no es un modelo entrenado, sino un archivo de resultados de experimentos de un benchmark de modelos fundacionales aplicados a senales EEG de oido (ear-EEG) para la tarea de estadificacion del sueno (sleep staging). Lo publica el usuario Zachary1150 y contiene checkpoints, metricas, predicciones, configuraciones y registros de ejecuciones que ya no estan en uso activo: experimentos de eficiencia de datos, presupuestos de etiquetas, personalizacion, pilotos tempranos y pruebas de humo.

El repositorio ocupa 392,1 GB y se creo el 24 de octubre de 2026, con ultima actualizacion el 3 de diciembre de 2026. Buena parte de su contenido esta empaquetado en archivos tar.gz y zip por partes para evitar el limite de 20 000 archivos de Hugging Face. Los resultados usados en el manuscrito principal se movieron a otro repositorio del mismo autor (`Zachary1150/ear-eeg-paired-scalp-paper-data`), y los archivos nuevos desde el 23 de octubre de 2026 se alojan aqui porque el repositorio hermano `Zachary1150/ear-eeg-fm-benchmark-dev` alcanzo ese limite.

Es relevante como referencia de reproducibilidad y trazabilidad de experimentos en investigacion con modelos fundacionales sobre biosenales, aunque no es un artefacto listo para inferencia ni para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de archivo de ejecuciones, no un modelo unico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (`best.pt`, `last.pt`, `best_method.pt`) y archivos empaquetados en `.tar.gz` y `.zip` |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura concreta porque agrupa ejecuciones de multiples experimentos del benchmark Ear-EEG FM. Los artefactos incluyen checkpoints en formato PyTorch (`.pt`), metricas, predicciones, configuraciones y logs generados por el codigo de entrenamiento que vive en un repositorio de codigo separado, con un registro de experimentos en `docs/ops/experiment-ledger.md` y un inventario en `docs/ops/run-inventory.md`.

Los datos provienen de los clusters de entrenamiento `pde`, `h100` y `h200`, copiados en octubre de 2026 antes de liberar las copias locales. El contenido no esta curado y muchas ejecuciones no se usan en ninguna publicacion. No se proporcionan detalles sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas.

## Capacidades

- Almacenamiento y trazabilidad de ejecuciones de entrenamiento de modelos fundacionales sobre ear-EEG.
- Checkpoints de modelos para la tarea de sleep staging (clasificacion de fases del sueno).
- Resultados de experimentos de eficiencia de datos y presupuestos de etiquetas.
- Resultados de experimentos de personalizacion por sujeto.
- Registros de pilotos tempranos, pruebas de humo y disenos de ejecucion heredados.
- Metadatos de integridad: manifiestos TSV con ruta, tamano y sha256 de cada miembro de los archivos empaquetados.
- No es un modelo invocable: no ofrece generacion de texto, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Reproduccion de experimentos: descargar los prefijos necesarios de este repositorio y del hermano `ear-eeg-fm-benchmark-dev` en un mismo checkout para reconstruir un directorio de ejecucion completo, segun indica la model card.
- Auditoria de integridad: verificar los archivos descargados contra los manifiestos `.manifest.tsv` (ruta, tamano y sha256) antes de reutilizarlos en analisis.
- Recuperacion de checkpoints no incluidos en el articulo: obtener `last.pt` y `best_method.pt` de las ejecuciones del manuscrito principal, que no se movieron al repositorio de datos del paper.
- Analisis de eficiencia de datos: estudiar las curvas de rendimiento frente a presupuesto de etiquetas a partir de las metricas y predicciones almacenadas.
- Estudio de personalizacion: comparar ejecuciones de personalizacion por sujeto para evaluar su impacto en sleep staging con ear-EEG.
- Arqueologia de experimentos: consultar ejecuciones antiguas y disenos heredados junto con el registro de experimentos del repositorio de codigo para reconstruir decisiones de diseno.
- Gestion de almacenamiento en Hugging Face: servir como ejemplo practico de empaquetado en tar.gz y zip por partes para sortear el limite de 20 000 archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa 392,1 GB; conviene descargar solo los prefijos o archivos necesarios.
- VRAM para inferencia: no disponible; depende del checkpoint concreto que se cargue, y la model card no especifica arquitectura ni tamano de parametros.
- GPU recomendadas: no disponible. Los datos se generaron en clusters con GPUs `h100` y `h200`, pero no se indica que hardware requiere la inferencia.
- GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo; los checkpoints son `.pt` de PyTorch y requieren el codigo del repositorio de entrenamiento para cargarse.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio es un archivo de ejecuciones de benchmark, no un modelo comparable con otros modelos publicados, y la informacion proporcionada no incluye modelos alternativos de referencia.

## Limitaciones y advertencias

- No es un modelo utilizable directamente: es un archivo de artefactos de experimentos sin curacion.
- Contenido no curado: muchas ejecuciones no se usan en ninguna publicacion y pueden ser pilotos, pruebas de humo o disenos heredados.
- Directorios potencialmente divididos entre dos repositorios (`ear-eeg-fm-benchmark-dev` y este), lo que exige descargar ambos prefijos para reconstruir una ejecucion.
- Los resultados del manuscrito principal viven en un tercer repositorio (`ear-eeg-paired-scalp-paper-data`); parte de esos archivos se elimino de aqui el 6 de noviembre de 2026, aunque permanece en el historial git.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial no esta claro y requiere consultar al autor.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- El codigo y el registro de experimentos estan en un repositorio separado no enlazado en la informacion disponible; sin ellos los checkpoints no son directamente interpretables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zachary1150/ear-eeg-fm-benchmark-runs-archive
- Repositorio hermano de desarrollo: https://huggingface.co/Zachary1150/ear-eeg-fm-benchmark-dev
- Datos del manuscrito principal: https://huggingface.co/Zachary1150/ear-eeg-paired-scalp-paper-data
