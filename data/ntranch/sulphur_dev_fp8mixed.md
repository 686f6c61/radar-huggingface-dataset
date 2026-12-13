# NTRanch/sulphur_dev_fp8mixed

## Resumen

`sulphur_dev_fp8mixed` es un espejo (mirror) de un unico fichero de pesos publicado originalmente por SulphurAI dentro del repositorio `SulphurAI/Sulphur-2-base`. El repositorio lo mantiene el usuario NTRanch con el proposito declarado de conservar una copia re-descargable del checkpoint sin ocupar espacio en su almacenamiento principal. No se trata de un modelo entrenado por NTRanch: el autor lo indica explicitamente en la model card.

El fichero `sulphur_dev_fp8mixed.safetensors` ocupa 29.161.842.846 bytes (unos 29,2 GB) y se distribuye sin modificaciones, con sha256 `41c999575859c528ff108022246a5524960a778c18742696971c9b0aadb4f70f`. Sulphur-2 es un derivado de LTX-2, el modelo de Lightricks, y se distribuye bajo la LTX-2 Community License Agreement con fecha de 5 de enero de 2026.

La relevancia de esta ficha es acotada: no aporta informacion nueva sobre el modelo subyacente, sino que documenta la procedencia, integridad y regimen legal de una copia espejo. Cualquier evaluacion tecnica de Sulphur-2 debe remitirse al repositorio upstream de SulphurAI, ya que la model card del espejo no incluye arquitectura, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LTX-2, Lightricks) |
| Parametros totales | no disponible (pesos en fp8 mixto de 29,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 mixto (unico fichero publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (Lightricks Ltd., 5 de enero de 2026) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de Sulphur-2 en la documentacion del espejo. El unico dato estructural es que se trata de un derivado (finetune) de `Lightricks/LTX-2`, segun las etiquetas del repositorio (`base_model:Lightricks/LTX-2`, `base_model:finetune:Lightricks/LTX-2`). La nomenclatura `fp8mixed` sugiere una cuantizacion en punto flotante de 8 bits con precision mixta por capas, pero no se detalla el esquema exacto ni que componentes quedan en mayor precision.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card se limita a declarar la procedencia del fichero y las obligaciones de licencia, sin informacion tecnica sobre el proceso de entrenamiento del modelo base ni del finetune.

## Capacidades

- No se documentan capacidades especificas en la informacion disponible.
- El modelo base es LTX-2, de Lightricks, pero la model card del espejo no describe modalidades ni tareas soportadas.
- No hay indicacion de soporte de tool calling ni function calling.
- No hay indicacion de capacidades de agente o razonamiento multi-paso.
- No hay indicacion de cobertura multilingue.
- No hay indicacion de modo thinking, vision o audio.

## Casos de uso

- Archivado y preservacion: el repositorio sirve para conservar una copia verificable del checkpoint mediante el hash sha256 publicado, util para equipos que necesitan garantizar reproducibilidad de descargas.
- Despliegue de inferencia con el checkpoint upstream: el fichero puede descargarse y cargarse en el runtime que SulphurAI documente para Sulphur-2, aunque las instrucciones deben consultarse en el repositorio original.
- Verificacion de integridad en pipelines de CI: el hash sha256 permite comprobar que los pesos descargados coinciden con la release original antes de incorporarlos a un entorno de produccion.
- Espejo interno para entornos con acceso restringido a Hugging Face: organizaciones que no pueden alcanzar el repo de SulphurAI pueden replicar este espejo en su propia infraestructura.
- Auditoria de licencia: el repositorio incluye `LICENSE.txt` con el texto completo del acuerdo, lo que facilita revisiones de cumplimiento antes de un uso comercial.
- Distribucion controlada a terceros: al notificar explicitamente las restricciones de la Seccion 4 y el Anexo A del acuerdo, el espejo puede servir como punto de redistribucion conforme a la Seccion 3.
- Pruebas de carga y almacenamiento: el tamano fijo de 29,2 GB resulta util para validar pipelines de descarga, cache y almacenamiento en infraestructura de ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero de pesos ocupa 29,2 GB en fp8 mixto, por lo que se necesita al menos ese volumen de memoria para cargarlo sin offloading.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; 29,2 GB de pesos exceden la VRAM de la mayoria de GPU consumer actuales, aunque no se detalla el reparto por capas ni el soporte de offloading.
- Opciones de despliegue: no disponibles; deben consultarse en el repositorio de SulphurAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sulphur_dev_fp8mixed (espejo) | no disponible (29,2 GB en fp8 mixto) | no disponible | LTX-2 Community License | Hugging Face (espejo de NTRanch) |
| SulphurAI/Sulphur-2-base (upstream) | no disponible | no disponible | LTX-2 Community License | Hugging Face (repo original) |
| Lightricks/LTX-2 (base) | no disponible | no disponible | LTX-2 Community License | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es un espejo de un unico fichero y no incluye codigo, tokenizador, configuracion ni documentacion tecnica adicional.
- La model card no aporta informacion sobre sesgos, alucinacion, limitaciones de contexto o cobertura idiomatica.
- La licencia LTX-2 Community License Agreement impone restricciones de uso recogidas en la Seccion 4 y el Anexo A, incluida una Acceptable Use Policy; es obligatorio revisarlas antes de cualquier despliegue.
- Las entidades que alcancen o superen el umbral de ingresos de "Commercial Entity" definido en el acuerdo necesitan una licencia comercial de pago de Lightricks.
- La redistribucion solo es conforme a la Seccion 3 si se notifica a los destinatarios la sujecion al acuerdo y se incluye una copia completa del mismo, como hace este repositorio.
- No hay garantia de mantenimiento del espejo por parte de NTRanch; se recomienda conservar el hash sha256 para verificar futuras descargas.
- Al no haber informacion sobre el pipeline ni sobre los idiomas, no es posible evaluar su idoneidad para produccion sin consultar el repositorio upstream.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/sulphur_dev_fp8mixed
- Repositorio upstream de Sulphur-2: https://huggingface.co/SulphurAI/Sulphur-2-base
- Modelo base LTX-2: https://huggingface.co/Lightricks/LTX-2
