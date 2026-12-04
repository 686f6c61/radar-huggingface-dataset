# onemunanoyo/Qwen3.8-Flash-Next-Abliterated-Sync

## Resumen

Qwen3.8-Flash-Next Abliterated Sync es una publicacion derivada del modelo Qwen3.8-Flash-Next de Alibaba Qwen, distribuida por el usuario onemunanoyo en Hugging Face. No se trata de un entrenamiento nuevo, sino de una transferencia quirurgica de la direccion de rechazo (refusal direction) extraida del modelo abliterado de Huihui AI sobre los pesos cuantizados del formato Sync-Strata de hiru2005. El objetivo es eliminar el comportamiento de rechazo del modelo original manteniendo intactas las escalas de cuantizacion y los 24.576 expertos MoE enrutados.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de abliteracion de precision controlada (fixed-scale, byte-auditable) que modifica solo 72 tensores densos de las capas 6 a 41, unos 431 MiB de un total de 30,45 GiB; por otro, expone las peculiaridades de un ecosistema de inferencia alternativo (Sync-Strata, Strata) que no sigue los canales habituales de llama.cpp, vLLM u Ollama. El modelo base declarado tiene 56.147.944.320 parametros segun los safetensors del repositorio, aunque el artefacto principal es un GGUF compartido de 32.692.038.016 bytes.

Conviene subrayar que la model card esta mayoritariamente en ingles, que el pipeline no esta declarado y que no se publican resultados de benchmarks en la informacion disponible. Esta ficha refleja fielmente esos huecos en lugar de rellenarlos con estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) derivado de Qwen3.8-Flash-Next; pesos en formato Sync-Strata con GGUF denso compartido y expertos enrutados en `experts.v2.bin` |
| Parametros totales | 56.147.944.320 (safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propietaria Sync-Strata (Gyro-S Hadamard-rotated, segun creditos de Agention); GGUF denso compartido; no se documentan niveles tipo Q4_K_M, Q8_0, etc. |
| Idiomas soportados | no disponibles |
| Licencia | qwen-community-1.0 (declarada como `other` con `license_name: qwen-community-1.0`) |
| Formato de pesos | GGUF (`Qwen3.8-Flash-Next-Abliterated-Sync-common.gguf`), parche binario (`.patch.bin`), safetensors en el repo base |
| Tamano del repo | 33,1 GB |
| Descargas | 606 |
| Fecha de creacion | 2026-11-27 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next original, un transformer con capas de mezcla de expertos (MoE). La model card menciona explicitamente 24.576 expertos MoE enrutados, almacenados en ficheros `experts.v2.bin` dentro de los packs Sync-XS, Sync-S y Sync-M. El artefacto publicado no reentrena nada: aplica una rotacion Hadamard (Gyro-S, atribuida a Agention) sobre los pesos cuantizados y transfiere un vector unitario de rechazo `r ∈ ℝ²⁵⁶⁰` extraido del modelo abliterado de Huihui AI. La operacion afecta solo a 72 tensores densos residuales en las capas 6 a 41, lo que supone aproximadamente 431 MiB de los 30,45 GiB del GGUF comun.

La innovacion tecnica principal es la preservacion de escalas: el parche no toca ninguna escala de cuantizacion ni ningun experto enrutado, y el autor publica un manifiesto (`patch_manifest.json`) con hashes SHA-256 por tensor, offsets y un script `apply_patch.py` de auditoria. El proceso se describe como "fixed-scale, byte-auditable". No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste por preferencias en el modelo base. Tampoco se detalla el mecanismo de atencion mas alla de la herencia del modelo Qwen original.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline declarado en la model card apuntan a un uso de chat multi-turno, aunque el pipeline oficial no esta declarado en los metadatos de Hugging Face.
- Razonamiento y codigo: heredadas del modelo base Qwen3.8-Flash-Next; no se documentan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Qwen suele incluir esta capacidad, pero no se verifica para este derivado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; la model card esta en ingles y japones, pero no se enumeran idiomas soportados por el modelo.
- Modo thinking: no se menciona en la informacion disponible; si el modelo base lo incorpora, el derivado no lo documenta.
- Vision o audio: no disponible.
- Efecto de la abliteracion: se espera reduccion del comportamiento de rechazo, pero no se cuantifica en la model card mas alla de la metrica de alineacion Gram y deriva ortogonal en `patch_report.json`.

## Casos de uso

- Investigacion sobre abliteracion y alineacion: el repositorio incluye el vector de rechazo (`refusal_dir.npy`), el informe de parche y el resumen de evaluacion, lo que permite reproducir y auditar la transferencia de direccion sobre pesos cuantizados. Es adecuado porque el autor publica hashes por tensor y un script de verificacion.
- Despliegue en el ecosistema Sync-Strata: el GGUF comun sustituye directamente al original en `models/native-gguf/` y es reconocido por Sync-XS, Sync-S y Sync-M sin flags adicionales. Util para quien ya opera este stack y quiere el comportamiento abliterado sin recompilar.
- Pruebas de robustez de filtros de seguridad: al disponer de un modelo con rechazo reducido y otro sin modificar (el original de Qwen), se pueden comparar respuestas y medir la eficacia de clasificadores externos. Requiere precauciones eticas y legales.
- Auditoria de integridad de pesos cuantizados: el parche de 431 MiB y el manifiesto permiten verificar que solo se modificaron los tensores declarados, util en pipelines de validacion de artefactos.
- Experimentacion con cuantizacion rotada (Gyro-S Hadamard): el modelo sirve como caso de estudio de cuantizacion con rotaciones ortogonales y su impacto en la calidad de las respuestas.
- Fine-tuning ligero sobre el GGUF comun: al mantener intactos los expertos enrutados y las escalas, se puede partir de este artefacto para ajustes posteriores sin perder la estructura de cuantizacion, aunque no se documenta soporte oficial para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `audit/eval_summary.json` con numeros agregados para Sync-XS y Sync-S, pero el contenido no se reproduce en la model card y no se ha podido consultar. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el GGUF comun pesa 30,45 GiB, por lo que la inferencia completa requiere al menos esa cantidad de memoria mas los expertos enrutados del pack Sync correspondiente; el total real dependera del pack (XS, S o M) y no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del artefacto, un despliegue completo no cabe en GPUs de consumo de 24 GB sin offloading o sin usar packs reducidos.
- ¿Cabe en consumer GPU?: el GGUF comun de 30,45 GiB no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin particionar o descargar a RAM/CPU. No se documentan variantes cuantizadas de menor tamano.
- Opciones de despliegue: el motor oficial es Sync-Strata (`sync up`, `sync chat`, API, GUI) y el binario `strata` con flags `--native` y `--ple-gguf` apuntando al mismo path. No se menciona compatibilidad con llama.cpp, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Abliterated Sync (este) | 56,1 B (MoE) | no disponible | qwen-community-1.0 | GGUF Sync-Strata + parche | Derivado abliterado con escalas fijas |
| Qwen/Qwen3.8-Flash-Next (base) | 56,1 B (MoE) | no disponible | qwen-community-1.0 | safetensors | Modelo original sin abliterar |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible | no disponible | no disponible | no disponible | Fuente del vector de rechazo, en BF16 |
| hiru2005/Sync-shared | no disponible | no disponible | no disponible | GGUF Sync-Strata | Pesos compartidos sin abliterar |

No se dispone de datos de rendimiento comparado (benchmarks) para ninguna de las filas, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La abliteracion elimina o reduce el rechazo, lo que puede facilitar la generacion de contenido danino, ilegal o inseguro. El uso en produccion requiere filtros externos y revision legal.
- La licencia qwen-community-1.0 impone condiciones adicionales al uso comercial; conviene revisar el fichero LICENSE del repositorio antes de desplegar.
- El modelo depende de un ecosistema propietario (Sync-Strata, Strata) no compatible de forma documentada con llama.cpp, vLLM u Ollama; la portabilidad es muy limitada.
- El autor advierte de no usar el boton de reparacion SHA-256 de Sync-Strata sobre `native-gguf`, porque sobrescribiria el parche abliterado con el original.
- Al ejecutar `strata` directamente, hay que pasar `--native` y `--ple-gguf` con la misma ruta; dos rutas distintas provocan registro duplicado de tensores densos.
- No se documentan idiomas soportados, contexto, benchmarks ni sesgos conocidos; la evaluacion cualitativa queda a cargo del usuario.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos de este tamano.
- El repositorio tiene 0 likes y 606 descargas en la fecha de consulta, lo que sugiere poca validacion comunitaria independiente.
- La fecha de creacion (2026-11-27) y el nombre del modelo base deben tratarse con cautela; conviene verificar la existencia y vigencia de los repositorios enlazados antes de integrarlos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/onemunanoyo/Qwen3.8-Flash-Next-Abliterated-Sync
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo abliterado de Huihui AI: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Sync-shared (hiru2005): https://huggingface.co/hiru2005/Sync-shared
- Sync-XS (hiru2005): https://huggingface.co/hiru2005/Sync-XS
- Sync-S (hiru2005): https://huggingface.co/hiru2005/Sync-S
- Sync-M (sync-strata): https://huggingface.co/sync-strata/Sync-M
- Repositorio Sync-Strata en GitHub: https://github.com/hiruhiru2005/sync-strata
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata-engine
- Motor Strata: https://github.com/Niko1221/Strata
