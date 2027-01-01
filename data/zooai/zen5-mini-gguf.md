# zooai/zen5-mini-gguf

## Resumen

`zooai/zen5-mini-gguf` es un repositorio de documentacion y metadatos de especificacion para la variante GGUF de Zen 5 Mini, distribuido por Zoo Labs Foundation como edicion abierta de investigacion (DeAI y DeSci) derivada del maestro canonico `zenlm/zen5-mini-gguf`. No aloja archivos de pesos GGUF en el momento de su publicacion: solo contiene la model card, avisos de licencia y sumas de verificacion.

El modelo subyacente se presenta como un fine-tune de la referencia upstream MiniMax-M2.5, tal como se indica en el campo `base_model_relation: finetune` y en el fichero NOTICE enlazado. La model card remite a `zenlm/zen5` para obtener pesos descargables de Zen 5 en formato MLX de 4 bits con 9.000 millones de parametros, lo que sugiere que el proyecto trabaja con modelos de la clase 9B.

Su relevancia actual es limitada pero informativa: sirve como punto de trazabilidad para el linaje Zen 5 / Mini y documenta la relacion con el modelo base MiniMax-M2.5 y con la infraestructura de investigacion federada de Zoo Network. Dado que no hay pesos ni resultados publicados, cualquier evaluacion tecnica debe hacerse contra los repositorios aguas arriba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (referencia upstream MiniMax-M2.5) |
| Parametros totales | No disponible (la variante Zen 5 en MLX 4-bit se documenta como 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (segun el identificador del repositorio; sin ficheros de pesos alojados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la documentacion disponible. La model card unicamente indica que Zen 5 Mini (GGUF) es un fine-tune de `zenlm/zen5-mini-gguf` y que su referencia upstream es MiniMax-M2.5. No se detallan datos de entrenamiento, numero de tokens, composicion del corpus ni si se aplicaron fases de RLHF o DPO.

La innovacion organizativa destacable no es tecnica del modelo sino de distribucion: el repositorio se presenta como una edicion de la Zoo Labs Foundation orientada a investigacion colectiva y evolucion federada dentro de `zoo.network`, con verificacion de integridad mediante el fichero SHA256SUMS. Los pesos descargables de Zen 5 se ofrecen en la variante MLX 4-bit de 9B en `zenlm/zen5`.

## Capacidades

- Generacion de texto: no confirmada en la informacion disponible; el repositorio no contiene pesos, por lo que no es un artefacto directamente ejecutable.
- Razonamiento, codigo y matematicas: no disponibles.
- Vision y audio: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Capacidad especial: distribucion trazable con sumas SHA256 y relacion explicita de fine-tune sobre el modelo base.

## Casos de uso

- Trazabilidad de linaje de modelos: usar los metadatos del repositorio para documentar de donde procede una variante GGUF de Zen 5 Mini y a que referencia upstream (MiniMax-M2.5) esta asociada, por ejemplo en fichas internas de cumplimiento o inventario de modelos.
- Auditoria de integridad: verificar los pesos descargados de otros repositorios del proyecto contra el fichero SHA256SUMS publicado, como paso previo en pipelines de despliegue.
- Investigacion federada DeAI/DeSci: emplear el repositorio como nodo de referencia en flujos de contribucion colectiva sobre `zoo.network`, donde cada participante necesita identificar la edicion exacta sobre la que trabaja.
- Evaluacion comparativa de cuantizaciones: documentar la relacion entre los pesos MLX 4-bit de `zenlm/zen5` y la variante GGUF, para decidir que formato desplegar en funcion del runtime disponible.
- Reproducibilidad academica: citar la version exacta (edicion Zoo Labs Foundation) en articulos o informes tecnicos que utilicen modelos Zen 5, garantizando que el lector pueda resolver el identificador completo.
- Integracion en catalogo de modelos de una organizacion: registrar la entrada en un indice interno que enlace a `zenlm/zen5` para la descarga real y use este repositorio solo como referencia de licencia Apache-2.0 y atribucion a Hanzo AI y Zoo Labs Foundation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio, que no aloja pesos. Para la variante Zen 5 de 9B en MLX 4-bit, la estimacion orientativa por tamano seria del orden de 6 GB en pesos, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no confirmado; no hay especificacion de cuantizaciones GGUF concretas (Q4_K_M, Q8_0, etc.) en este repositorio.
- Opciones de despliegue: no disponibles. Los formatos citados (GGUF y MLX) apuntan a llama.cpp, Ollama o LM Studio para GGUF y a MLX para Apple Silicon, pero no se documenta compatibilidad explicita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zooai/zen5-mini-gguf | No disponible (variante Zen 5: 9B) | No disponible | Apache-2.0 | Solo documentacion; sin pesos |
| zenlm/zen5-mini-gguf | No disponible | No disponible | Apache-2.0 | Maestro canonico del linaje |
| zenlm/zen5 | 9B (MLX 4-bit) | No disponible | No disponible | Pesos descargables |
| MiniMax-M2.5 (upstream) | No disponible | No disponible | No disponible | Referencia upstream |

## Limitaciones y advertencias

- El repositorio no contiene pesos GGUF; intentar descargarlo para inferencia directa fallara.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica para este modelo concreto.
- La licencia Apache-2.0 consta en el repositorio, pero el NOTICE y el modelo base (MiniMax-M2.5) pueden imponer condiciones adicionales que deben revisarse antes de un uso comercial.
- No se especifican cuantizaciones concretas ni contexto, por lo que no se puede planificar capacidad de ventana ni presupuesto de memoria a partir de esta ficha.
- El campo de idiomas esta vacio: no se garantiza soporte de castellano ni de otros idiomas.
- El repositorio fue creado y actualizado el mismo dia y no registra descargas ni likes, lo que indica ausencia de validacion por parte de la comunidad.
- Para produccion, usar como referencia `zenlm/zen5` (MLX 4-bit) o el maestro canonico, y verificar siempre contra SHA256SUMS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen5-mini-gguf
- Modelo base declarado: https://huggingface.co/zenlm/zen5-mini-gguf
- Pesos Zen 5 (MLX 4-bit, 9B): https://huggingface.co/zenlm/zen5
- Aviso de atribucion (NOTICE): https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/NOTICE
- Sumas de verificacion (SHA256SUMS): https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/SHA256SUMS
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
