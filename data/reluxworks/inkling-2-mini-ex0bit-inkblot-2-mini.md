# reluxworks/Inkling-2-Mini-ex0bit-inkblot-2-mini

## Resumen

Inkling-2-Mini-ex0bit-inkblot-2-mini es un contenedor de parche de pesos (weightspace replacement patch) publicado por reluxworks. No es un modelo entrenado de forma independiente, sino una representacion compacta y verificable de las diferencias entre el checkpoint base thinkingmachines/Inkling-2-Mini y la edicion Ex0bit/Inkblot-2-mini, producida por Eric E. (Tensorbend.ai Research). El contenedor incluye unicamente las coordenadas y valores modificados, lo que reduce el artefacto de 18,18 GiB a 956,58 MiB (5,14% del fichero de pesos original).

El modelo subyacente es un transformer con mezcla de expertos (MoE) de aproximadamente 24,4B parametros en los expertos cuantizados, con pesos de vision y un fichero mtp.safetensors asociado. La edicion Inkblot-2-mini se enmarca en la linea de investigacion de looped transformers y mejora recursiva (Recursive-Self-Improving-Loopers) del autor original. El parche no altera los expertos MoE cuantizados (F8_E4M3 / U8), los pesos de vision ni el modulo mtp.

La relevancia de este artefacto es de infraestructura: permite distribuir y aplicar ediciones de pesos de forma reproducible y bit-exacta, con verificacion criptografica contra el checkpoint base. Para desarrolladores que trabajan con variantes de modelos, representa un mecanismo de versionado de pesos mas que un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes de looped transformer (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (expertos MoE cuantizados de ~24,4B en el checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos MoE en F8_E4M3 / U8; tensores editados en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (replacements.safetensors, base-tensor-sha256.json) |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: es un parche de reemplazo de pesos generado con weightspace-tools 0.2.0 a partir de dos checkpoints fijados por revision. Contiene 325 tensores en forma completa y 2 tensores dispersos en BF16/FP32, con 501.285.796 entradas modificadas respecto al base. La verificacion round-trip con weightspace apply reproduce 1.244/1.244 tensores de forma bit-identica y el SHA-256 completo del fichero de pesos editado.

El modelo base Inkling-2-Mini, segun los tags, combina arquitectura MoE con looped transformer y se asocia a la linea de mejora recursiva. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- El contenedor no aporta capacidades propias; hereda las del checkpoint base Inkling-2-Mini una vez aplicado el parche.
- Aplicacion bit-exacta de ediciones de pesos sobre el checkpoint base, con verificacion por SHA-256.
- Verificacion de checkpoint base incorrecto mediante el mapa de digests base-tensor-sha256.json.
- Preservacion intacta de expertos MoE cuantizados, pesos de vision y modulo mtp.
- Distribucion compacta de variantes de modelos (5,14% del tamano del fichero de pesos).
- Compatibilidad con el ecosistema weightspace (weightspace apply, weightspace replacement).
- Capacidades concretas de generacion, razonamiento, codigo o tool calling del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Distribucion de variantes de modelos: publicar una edicion de pesos como parche de ~1 GB en lugar de un checkpoint completo de 18 GiB, reduciendo costes de almacenamiento y ancho de banda en registros internos.
- Reproducibilidad de experimentos: reconstruir de forma bit-exacta la edicion Ex0bit/Inkblot-2-mini a partir del checkpoint base y el parche, con verificacion criptografica del resultado.
- Auditoria de cambios de pesos: inspeccionar que tensores y coordenadas modifica una edicion concreta (325 tensores, 501.285.796 entradas) para analisis de seguridad o forense de modelos.
- Pipelines de CI/CD de modelos: integrar weightspace apply en un flujo automatizado que valide el SHA-256 del checkpoint base y del resultado antes de desplegar una variante.
- Gestion de linaje de modelos: mantener trazabilidad entre el modelo original, la edicion y el parche mediante revisiones fijadas y digests documentados.
- Control de versiones de pesos en equipos de investigacion: almacenar solo deltas de pesos en repositorios ligeros y reconstruir checkpoints completos bajo demanda.
- Despliegue de variantes especializadas: aplicar la edicion sobre el base y servir el modelo resultante con las herramientas habituales, siempre que se disponga del checkpoint base y de los recursos de inferencia correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El parche en si requiere ~1 GB de disco; la inferencia requiere el checkpoint base completo (~18,18 GiB en BF16/FP32) mas el parche aplicado.
- VRAM estimada para inferencia del modelo resultante: no disponible en la informacion proporcionada; depende del checkpoint base Inkling-2-Mini.
- GPU recomendadas: no disponibles; el checkpoint base de ~24,4B en expertos MoE cuantizados probablemente requiere GPUs de datacenter (A100, H100) o soluciones multi-GPU, aunque este dato no se confirma en la informacion.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: weightspace apply para reconstruir el checkpoint; el runtime de inferencia del modelo base no se especifica en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reluxworks/Inkling-2-Mini-ex0bit-inkblot-2-mini | Parche de pesos sobre Inkling-2-Mini | ~24,4B (expertos MoE del base) | no disponible | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base MoE | ~24,4B (expertos cuantizados) | no disponible | no disponible | Hugging Face |
| Ex0bit/Inkblot-2-mini | Edicion del base | ~24,4B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base exacto (revision c9d0283...) el parche no es aplicable ni verificable.
- El parche solo cubre 327 tensores editados; los expertos MoE cuantizados, los pesos de vision y mtp.safetensors no se incluyen y deben obtenerse del checkpoint base.
- La autoria original de la edicion es de Eric E. (Tensorbend.ai Research); el contenedor no implica endorsement por parte del autor.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas del modelo resultante; dependen integramente del checkpoint base.
- El modelo base aparece con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- La licencia Apache 2.0 se aplica al contenedor del parche; conviene verificar la licencia del checkpoint base y de la edicion original antes de uso comercial.
- No se documentan pipelines, idiomas ni contextos soportados, por lo que no es posible garantizar comportamiento en produccion sin evaluacion propia.

## Enlaces

- Hugging Face (contenedor del parche): https://huggingface.co/reluxworks/Inkling-2-Mini-ex0bit-inkblot-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edicion original: https://huggingface.co/Ex0bit/Inkblot-2-mini
- Repositorio de investigacion: https://github.com/eelbaz/Recursive-Self-Improving-Loopers
- Weightspace Index: https://weightspaceindex.com
