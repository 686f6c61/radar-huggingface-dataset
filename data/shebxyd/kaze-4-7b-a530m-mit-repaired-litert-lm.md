# shebxyd/Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM

## Resumen

Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM es un repositorio derivado creado por el usuario shebxyd, pensado como distribucion en formato LiteRT-LM del modelo base shebxyd/Kaze-4.7B-A530M-MIT-Repaired. El modelo base es un transformer MoE de arquitectura Qwen2-MoE con 4.700 millones de parametros totales y 530 millones activos, segun se desprende del nombre del repositorio y de las etiquetas declaradas (qwen2_moe). Su proposito es la ejecucion en dispositivos edge mediante el runtime LiteRT, no la investigacion de frontier.

La relevancia del repositorio radica en su estado de publicacion: la model card documenta que la exportacion nativa con litert-torch 0.12.0 ha fallado y que no se han generado artefactos. Por tanto, a fecha de creacion (30 de diciembre de 2026), el repositorio no contiene pesos ni paquetes ejecutables: es un registro del intento de conversion fallido, no un modelo desplegable.

No hay datos publicados sobre idiomas, contexto, datasets de entrenamiento ni benchmarks, y el repositorio no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Qwen2-MoE (segun tags) |
| Parametros totales | 4,7 mil millones (según nombre del repositorio) |
| Parametros activos | 530 millones (según nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM previsto; actualmente sin artefactos generados |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2-MoE: un transformer decoder-only con capas de mezcla de expertos (*mixture of experts*), con 4,7B parametros totales y 530M activos por token. Esta configuracion es la tipica de modelos de eficiencia computacional que buscan baja latencia por token manteniendo una capacidad de almacenamiento de conocimiento mayor que un dense equivalente de 530M.

Sin embargo, la model card no aporta informacion sobre dataset de entrenamiento, numero de tokens vistos, si hubo RLHF o DPO, ni detalles de la tecnica de enrutado. La exportacion a LiteRT-LM mediante litert-torch 0.12.0 fallo durante la conversion: el operador aten.histc.default no tiene lowering implementado para el modelo qwen2_moe, lo que provoca un RuntimeError en la fase de exportacion nativa (export_hf=False).

## Capacidades

- No se han publicado capacidades verificadas en la informacion disponible.
- El base model esta etiquetado como qwen2_moe y finetune de shebxyd/Kaze-4.7B-A530M-MIT-Repaired, por lo que se espera generacion de texto y razonamiento, pero no hay validacion empirica publicada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidad especial: no disponible.
- Objetivo declarado de esta version: servir como distribucion LiteRT-LM para ejecucion en edge; no se confirma que produzca inferencia valida por ausencia de artefactos.

## Casos de uso

- Prueba de compatibilidad edge: verificar si futuras versiones de litert-torch (posteriores a 0.12.0) implementan el lowering de aten.histc.default y permiten exportar qwen2_moe. Este repositorio sirve como punto de partida reproducible para ese test.
- Punto de partida para desarrolladores de LiteRT que necesiten un caso de fallo documentado en la conversion de arquitecturas MoE y quieran contribuir al runtime con un PR de lowering.
- Investigacion sobre despliegue en dispositivos de baja memoria: un sistema MoE de 4,7B/530M es conceptualmente adecuado para inferencia con presupuestos de VRAM reducidos, aunque no hay todavia paquete confirmado para probarlo.
- Reproducibilidad de procesos de exportacion: el stack de versiones (litert-torch 0.12.0) y la traza de error permiten auditar y comparar con otras exportaciones de qwen2_moe en entornos controlados.
- Evaluacion comparativa de fallos de conversion: util como fila en un estudio de compatibilidad LiteRT respecto a Qwen2-MoE, Mixtral u otros modelos MoE.
- Replicacion del pipeline para otros formatos: el registro de error puede guiar la exportacion manual a GGUF o safetensors de forma alternativa, aunque esta no se ha realizado ni validado en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio (no hay artefactos). Para un modelo MoE de 4,7B totales en bf16 se podria estimar del orden de 9 a 10 GB, pero el dato no esta verificado aqui.
- GPU recomendadas en exportacion: no disponible.
- Aptitud para GPU de consumo: no confirmada por ausencia de pesos.
- Opciones de despliegue: LiteRT-LM es el destino previsto; no hay paquete confirmado. vLLM, llama.cpp, Ollama y TGI no se mencionan ni aplican a este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shebxyd/Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM | 4,7B totales / 530M activos | no disponible | MIT | Solo codigo/metadatos; sin artefactos LiteRT |
| shebxyd/Kaze-4.7B-A530M-MIT-Repaired | 4,7B / 530M activos | no disponible | MIT | Repositorio base |
| Qwen1.5-MoE-A2.7B | 14,3B totales / 2,7B activos | 32.768 | Apache 2.0 / Qwen | Pesos publicados |
| Qwen2-MoE (Qwen2-57B-A14B clase) | 57B / 14B activos | 32.768 | Apache 2.0 / Qwen | Pesos publicados |

Las comparativas con modelos publicos de la familia Qwen se aportan como referencia contextual de arquitectura; no se han encontrado cifras comparativas de benchmarks publicadas en este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene artefactos: export_hf devolvio False y los artefactos generados son []. No es directamente ejecutable en LiteRT-LM.
- La exportacion falla por un lowering ausente (aten.histc.default) en litert-torch 0.12.0; no hay solucion documentada en la model card.
- No se especifican idiomas, contexto, dataset de entrenamiento ni benchmarks, lo que impide evaluar calidad, riesgos de alucinacion o sesgos.
- Uso comercial: la licencia MIT es permisiva, pero la ausencia de pesos validados impide su uso en produccion hoy.
- El nombre del repositorio indica "Repaired" en el modelo base, sin explicar que reparacion se aplico; conviene precaucion ante posibles artefactos de conversion o alineacion.
- No hay informacion sobre uso responsable, seguridad o sesgos del modelo base.

## Enlaces

- Modelo LiteRT-LM: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM
- Modelo base: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired
- Licencia MIT: https://opensource.org/licenses/MIT
- Runtime LiteRT-LM: no disponible en la busqueda; referencia general: https://ai.google.dev/edge/litert
- Repositorio de litert-torch: no disponible
- Paper o demo: no disponible
