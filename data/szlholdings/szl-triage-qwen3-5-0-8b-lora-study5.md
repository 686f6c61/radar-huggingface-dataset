# SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5

## Resumen

`szl-triage-qwen3.5-0.8b-lora-study5` es un repositorio publicado por la organizacion SZLHOLDINGS en Hugging Face que, segun la auditoria recogida en su propia model card (fechada el 21 de diciembre de 2026), **no contiene pesos de modelo**. El repositorio aloja 10 ficheros con un total de 641 161 bytes, todos ellos scripts, recibos y material de trazabilidad; ninguna de esas entradas son ficheros de pesos. El nombre sugiere un adaptador LoRA de triaje ("triage") entrenado sobre el modelo base `unsloth/Qwen3.5-0.8B`, pero los pesos de ese hipotetico adaptador no estan en este namespace.

El repositorio se clasifica a si mismo como "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)" y aparece etiquetado con `szl-kind:card-only`, lo que confirma que es un artefacto documental y de linaje dentro del ecosistema interno de SZLHOLDINGS, no un modelo descargable. La libreria declarada es `peft`, coherente con la intencion declarada de publicar un adaptador LoRA, y la licencia indicada es Apache 2.0.

Su relevancia practica es limitada para desarrolladores externos: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el propio autor senala que cero descargas es lo esperado para repositorios de linaje, herramientas e historicos. Cualquier evaluacion tecnica del modelo debe remitirse al modelo base (`unsloth/Qwen3.5-0.8B`) o a la ubicacion real de los pesos, que no se indica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; el modelo base declarado es `unsloth/Qwen3.5-0.8B`) |
| Parametros totales | no disponible (el identificador sugiere 0.8B para el modelo base, no verificado en este repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ninguno; el repositorio no contiene ficheros de pesos (10 ficheros, 641 161 bytes en total) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura efectiva del artefacto: la auditoria recursiva del arbol del repositorio no encontro ningun fichero de pesos, por lo que no es posible inspeccionar capas, dimensiones, tipo de atencion ni configuracion. La unica referencia arquitectonica es indirecta: el campo de modelo base apunta a `unsloth/Qwen3.5-0.8B`, y la libreria declarada es `peft`, lo que es consistente con un adaptador LoRA de rango bajo sobre ese modelo base, pero ninguno de esos dos hechos se puede verificar desde el contenido del repositorio.

Tampoco se documentan datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo etapas de RLHF, DPO o similar. La model card se limita a describir el estado del repositorio (kit de estudio y scripts) y a remitir a recibos de auditoria interna alojados en `SZLHOLDINGS/wave-logs`, rutas `mesh/2026-12-06/ouroboros/lap105-model-audit/` y `mesh/2026-12-21/org-model-audit/`. No se han encontrado innovaciones tecnicas descritas (decodificacion especulativa, atencion lineal, thinking mode u otras) en la informacion proporcionada.

## Capacidades

- No se puede confirmar ninguna capacidad funcional del modelo, porque el repositorio no contiene pesos ni configuracion ejecutable.
- Generacion de texto: no verificable; el pipeline declarado en metadatos es `text-generation`, pero es un campo de catalogo, no una comprobacion de inferencia.
- Razonamiento, codigo y matematicas: no disponibles.
- Tool calling / function calling: no disponible, aunque los tags del repositorio incluyen `tooling`, que describe la naturaleza del repositorio, no una capacidad del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponibles.

## Casos de uso

- Auditoria de linaje de modelos: el repositorio sirve como registro verificable de que existio un trabajo de estudio denominado `study5` sobre un modelo base Qwen3.5-0.8B, con recibos fechados el 6 y el 21 de diciembre de 2026. Se usaria consultando los ficheros de auditoria y las rutas de `wave-logs` para reconstruir la procedencia.
- Trazabilidad de gobernanza interna: los campos `szl-audit:2026-12-21` y `szl-kind:card-only` permiten a la organizacion clasificar el artefacto dentro de su scorecard de gobernanza y distinguirlo de repositorios con pesos reales.
- Plantilla de model card unificada: el texto de la card sirve como ejemplo reproducible de como la auditoria LAP105 reescribe tarjetas obsoletas o placeholder conservando el contenido original debajo.
- Referencia de nomenclatura para adaptadores LoRA: el nombre del repositorio documenta una convencion (`<organizacion>/<tarea>-<modelo-base>-lora-<estudio>`) que puede reutilizarse al publicar adaptadores reales en otros espacios.
- Base para localizar el artefacto real: al declarar explicitamente que los pesos no estan en este namespace, el repositorio evita que un desarrollador externo lo confunda con un modelo descargable y le redirige a buscar el modelo base `unsloth/Qwen3.5-0.8B`.
- Punto de partida para reproducir el estudio: los 10 ficheros de scripts y recibos permitirian, en principio, reconstruir el procedimiento de entrenamiento del adaptador si se dispusiera del dataset y del entorno interno, aunque no se documenta ninguno de los dos en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplicable; el repositorio no contiene pesos que puedan cargarse.
- GPU recomendadas: no disponible. Como referencia no verificada, un modelo de 0.8B en precision de 16 bits ocuparia del orden de 1.6 GB solo en pesos, pero ese calculo corresponde al modelo base declarado, no a este repositorio.
- Encaje en GPU de consumo: no aplicable a este repositorio; no hay ficheros de pesos que cargar.
- Opciones de despliegue: no disponibles. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y sin pesos ni configuracion no es posible validarla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Observaciones |
|---|---|---|---|---|---|
| `SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5` | no disponible (nombre sugiere 0.8B) | no disponible | Apache 2.0 | Ninguna; 0 ficheros de pesos | Kit de estudio y recibos; 10 ficheros, 641 161 bytes |
| `unsloth/Qwen3.5-0.8B` (modelo base declarado) | no disponible en la informacion proporcionada | no disponible | no disponible | No verificado en esta busqueda | Modelo base al que apunta el campo de metadatos |
| Alternativas de ~0.8B con licencia permisiva | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

La comparativa con alternativas de la misma categoria no se puede completar con datos de la informacion proporcionada: no se han consultado benchmarks ni fichas de otros modelos de ~0.8B.

## Limitaciones y advertencias

- Ausencia total de pesos: la auditoria del 21 de diciembre de 2026 confirma que no existe ningun fichero de pesos en el arbol recursivo del repositorio. No es desplegable ni ejecutable.
- Riesgo de confusion por el nombre: el identificador incluye `qwen3.5-0.8b-lora`, lo que puede llevar a un desarrollador a asumir que descarga un adaptador funcional; la card advierte explicitamente de lo contrario.
- Cero descargas y cero likes: coherente con un artefacto interno de linaje, pero indica ausencia de validacion externa o uso comunitario.
- Idiomas no disponibles: no se documenta cobertura linguistica alguna.
- Sesgos conocidos: no disponibles; sin pesos ni datos de entrenamiento no es posible evaluar sesgos.
- Riesgo de alucinacion: no evaluable en este repositorio; cualquier afirmacion sobre el comportamiento del supuesto adaptador carece de respaldo.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial, pero al no existir pesos la licencia no habilita ningun uso de inferencia sobre este artefacto.
- Gobernanza propietaria: la card remite a un scorecard interno y a rutas de `wave-logs` en el espacio de nombres de SZLHOLDINGS; esos recibos pueden no ser accesibles publicamente.
- Fechas y nombres futuros: la informacion incluye identificadores y auditorias fechados en diciembre de 2026 y una referencia a Qwen3.5, elementos que deben verificarse contra las fuentes oficiales antes de citarlos en documentacion tecnica.
- Metadatos de catalogo no verificados: el pipeline `text-generation` y el tag `tooling` provienen de campos declarativos y no de una ejecucion real del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5
- Modelo base declarado: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio de codigo de la organizacion: https://github.com/szl-holdings
- Recibos de auditoria (referenciados en la card, no verificados): `SZLHOLDINGS/wave-logs`, rutas `mesh/2026-12-21/org-model-audit/` y `mesh/2026-12-06/ouroboros/lap105-model-audit/`
