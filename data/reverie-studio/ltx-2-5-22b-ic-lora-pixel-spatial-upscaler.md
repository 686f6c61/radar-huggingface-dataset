# reverie-studio/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler

## Resumen

El LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler es un adaptador LoRA de tipo IC-LoRA publicado por Reverie Studio como espejo exacto (copias byte a byte verificadas con SHA-256) del adaptador oficial de Lightricks para su modelo de generacion de video LTX-2.5 de 22.000 millones de parametros. Su funcion concreta es el reescalado espacial de video de 2x sobre un video existente, dentro del pipeline video-to-video: recibe una referencia a la mitad de la resolucion de salida (factor de reescalado de referencia 2) y reconstruye la version de mayor resolucion.

No es un modelo autonomo, sino un adaptador que debe cargarse sobre el modelo base Lightricks/LTX-2.5 (etiquetado con relacion `adapter`). El peso distribuido ocupa 0,3 GB en formato safetensors (la mayor parte del repositorio corresponde al archivo de pesos y a los ficheros legales), lo que confirma que se trata de un LoRA de bajo rango, no de un checkpoint completo.

La relevancia practica es de nicho pero clara: permite post-procesar video generado o grabado para duplicar su resolucion espacial sin necesidad de reentrenar ni de descargar de nuevo el modelo base, y el espejo de Reverie elimina el requisito de tener cuenta en Hugging Face para acceder a los pesos. Creado y actualizado el 31 de diciembre de 2026, el repositorio no registra descargas ni likes al momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (IC-LoRA) sobre el modelo de video LTX-2.5; el tipo de arquitectura del modelo base es no disponible en la informacion proporcionada |
| Parametros totales | Adaptador de bajo rango (no se indica el numero de parametros); el modelo base asociado es de 22B |
| Parametros activos | No disponible (el modelo base no se describe como MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye el peso en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2.x Community License Agreement (licencia `other`; texto incluido en el repositorio y en el repositorio GitHub de Lightricks) |
| Formato de pesos | safetensors (`ltx-2.5-22b-ic-lora-pixel-spatial-upscaler-x2-1.0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un IC-LoRA (LoRA condicionada por imagen/control) acoplado al modelo LTX-2.5 (22B) de Lightricks. La tarea declarada en la model card es el reescalado espacial en pixeles con factor 2: el adaptador modifica el comportamiento del modelo base para una tarea de supervision, consistente con el prefijo "IC", donde la condicion de entrada es el video de referencia y el objetivo es la reconstruccion a doble resolucion espacial.

No se publica en la informacion disponible ningun detalle sobre la arquitectura interna del modelo base (tipo de transformer, atencion lineal o hibrida, decodificacion especulativa), el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el rango del LoRA, los modulos atendidos ni el proceso de entrenamiento del adaptador. La unica especificacion operativa explicita es que el video de referencia debe proporcionarse a la mitad de la resolucion de salida (referencia con factor de reescalado 2).

## Capacidades

- Reescalado espacial de video 2x en flujos video-to-video sobre un video existente.
- Consistencia guiada por la referencia: el adaptador espera el video de referencia a la mitad de la resolucion final.
- Integracion con el modelo base LTX-2.5 (22B) como adaptador de peso adicional; no funciona de forma independiente.
- Capacidades de generacion, razonamiento, codigo, matematicas, vision, tool calling y agentes: no disponibles para este adaptador (es un modulo de video-to-video, sin modelo de lenguaje propio descrito).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales adicionales (modo de razonamiento, audio, etc.): no disponibles.

## Casos de uso

- Post-procesado de video generado por LTX-2.5: tras generar un clip a resolucion base, aplicar el adaptador con el video original como referencia a media resolucion para obtener una version 2x mas nitida antes de la entrega.
- Restauracion de material de archivo de baja resolucion: escalar grabaciones con detalle limitado duplicando la resolucion espacial, usando el propio material como referencia condicionada.
- Pipeline de produccion publicitaria: generar borradores rapidos a baja resolucion para revision creativa y, una vez aprobados, aplicar el upscaler 2x solo en los planos finales, reduciendo el coste de generacion.
- Previsualizacion editorial y montaje: escalar proxies de bajo peso para revision en monitores de alta densidad sin re-renderizar la secuencia completa.
- Acondicionamiento para etapas posteriores: usar la salida 2x como entrada mas limpia para modelos de interpolacion de frames o composicion, donde la resolucion espacial reduce artefactos encadenados.
- Flujos locales sin cuenta de Hugging Face: al ser un espejo completo y verificado, el adaptador puede integrarse en aplicaciones de escritorio o entornos aislados que descargan pesos de un mirror propio y no pueden autenticarse contra Hugging Face.
- Experimentacion investigadora en superresolucion de video condicionada por referencia: el adaptador sirve como punto de partida reproducible (SHA-256 y `SHA256SUMS` incluidos) para comparar resultados de escalado 2x con el baseline del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base LTX-2.5 tiene 22B de parametros, por lo que la inferencia real depende de la precision y del framework de ejecucion, datos que no se proporcionan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el adaptador es un LoRA safetensors para el modelo base LTX-2.5).
- Latencia y throughput estimados: no disponibles.
- Espacio en disco adicional: el adaptador ocupa 0,3 GB en el repositorio, mas el modelo base LTX-2.5 necesario para cargarlo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reverie-studio/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler | IC-LoRA video-to-video (up scaling 2x) | Lightricks/LTX-2.5 (22B) | no disponible | LTX-2.x Community License | Espejo del original en Hugging Face, sin registro requerido |
| Lightricks/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler | IC-LoRA video-to-video (up scaling 2x) | Lightricks/LTX-2.5 (22B) | no disponible | LTX-2.x Community License | Original en Hugging Face (commit `0d85601add8298d431507144d370c9aa00ac7863`) |
| Otros adaptadores LoRA sobre LTX-2.5 | no disponible | Lightricks/LTX-2.5 (22B) | no disponible | LTX-2.x Community License | no disponible |

La diferencia entre este espejo y el original es unicamente de distribucion: los pesos son identicos byte a byte y la model card original se conserva como `ORIGINAL_README.md`.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base Lightricks/LTX-2.5 (22B) para ejecutarse.
- La referencia debe entregarse a la mitad de la resolucion de salida (factor de reescalado de referencia 2); no se documentan otros factores ni escalados arbitrarios.
- Licencia restrictiva: la LTX-2.x Community License impone restricciones de uso bajo las secciones 4 y el anexo A (Attachment A), y las entidades con ingresos anuales iguales o superiores a 10.000.000 USD necesitan una licencia comercial de pago de Lightricks (seccion 2) para cualquier uso que no sea no comercial.
- Aplica ademas la Acceptable Use Policy de Lightricks (politica incluida en el repositorio como PDF, actualizada el 3 de noviembre de 2026).
- No se documenta el numero de parametros activos ni el rango del LoRA, lo que dificulta estimar el coste computacional incremental frente al modelo base.
- No hay datos de benchmarks, de sesgo, de riesgo de alucinacion ni de limitaciones de idioma o de contexto; no pueden evaluarse a partir de la informacion disponible.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia publica de uso ni de validacion comunitaria independiente.
- Reverie Studio no esta afiliado ni avalado por Lightricks, segun la propia model card.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/reverie-studio/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler
- Hugging Face (original de Lightricks): https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler
- Repositorio GitHub de Lightricks LTX-2: https://github.com/Lightricks/LTX-2
- Licencia LTX-2.x Community License: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Acceptable Use Policy de Lightricks: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
