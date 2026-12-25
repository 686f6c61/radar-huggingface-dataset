# zenlm/zen5-pro-gguf

## Resumen
Zen 5 Pro GGUF (`zenlm/zen5-pro-gguf`) es un repositorio de la familia Zen LM, mantenido por zenlm y asociado a Hanzo AI, Inc. y Zoo Labs Foundation. La model card lo declara explicitamente como "superseded": un repositorio de staging legado que ha sido retirado y cuyos artefactos GGUF de terceros sin marca se han eliminado como parte de una auditoria de licencias que la organizacion denomina "Zen LM Pure Apache-2.0 audit".

El problema que aborda actualmente este repositorio no es el de ofrecer un modelo utilizable, sino el de retirar builds heredados y redirigir a las versiones canonicas verificadas: Zen 5 (`zenlm/zen5`), Zen 6 (`zenlm/zen6-mlx` y `zenlm/zen6-nano`) y Zen 7 (`zenlm/zen7-35b-a3b-GGUF` y `zenlm/zen7-35b-a3b`). La licencia declarada es Apache-2.0.

Su relevancia hoy es principalmente documental y de trazabilidad: el repo sigue ocupando 604,1 GB y registra 991 descargas, pese a que la propia model card invita a no utilizarlo. Para evaluar un Zen LM en produccion conviene consultar las releases canonicas enlazadas, no este staging.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo se presenta como un conjunto de artefactos GGUF, sin listar niveles concretos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No hay informacion en la model card sobre la arquitectura del modelo (tipo de transformer, atencion, capas, vocabulario) ni sobre el entrenamiento: numero de tokens, composicion del dataset, fases de RLHF, DPO u otro post-entrenamiento, o innovaciones tecnicas como decodificacion especulativa. El README se limita a un aviso de retirada y a listar releases canonicas.

El unico dato tecnico implicito es el formato: el sufijo `-gguf` y el tamano del repositorio (604,1 GB) indican un despliegue pensado para inferencia cuantizada con llama.cpp o runtimes compatibles, pero no se detalla el numero de checkpoints ni los niveles de cuantizacion disponibles.

## Capacidades
No se documentan capacidades funcionales en la informacion disponible. La model card no menciona generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, uso en agentes ni capacidades multilingues para este repositorio.

- Estado del repositorio: retirado ("superseded"), con artefactos heredados eliminados.
- Generacion de texto: no disponible.
- Razonamiento y matematicas: no disponible.
- Codigo y tool calling: no disponible.
- Capacidades multimodales: no disponible.
- Idiomas: no disponible.

## Casos de uso
- Evaluacion de trazabilidad de licencias: consultar este repositorio para verificar que builds antiguos han sido retirados durante la auditoria Apache-2.0 de Zen LM.
- Redireccion a releases canonicas: usar el README como punto de partida para localizar `zenlm/zen5`, `zenlm/zen6-mlx`, `zenlm/zen6-nano` o `zenlm/zen7-35b-a3b` para despliegues reales.
- Auditoria de repositorios heredados: comprobar diferencias entre artefactos de terceros sin marca y releases verificadas con informe (`eval_report.json` en la release Zen 5).
- Planificacion de almacenamiento: dimensionar el espacio en disco que consume un staging de 604,1 GB antes de decidir su eliminacion.
- Documentacion interna de dependencias: registrar que este ID corresponde a un modelo obsoleto para evitar que pipelines sigan apuntando a el.
- Migracion de configuraciones GGUF: sustituir referencias a este ID por el repositorio GGUF actual (`zenlm/zen7-35b-a3b-GGUF`) en scripts de descarga y despliegue.

No se recomienda su uso como modelo de inferencia en produccion: la propia model card lo marca como retirado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible (el tamano del repo, 604,1 GB, refleja el conjunto de artefactos, no una unica configuracion de inferencia).
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: tecnicamente compatible con runtimes GGUF (llama.cpp, Ollama y derivados), aunque el repositorio esta retirado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | zenlm/zen5-pro-gguf (este repo) | zenlm/zen7-35b-a3b-GGUF | zenlm/zen5 |
|---|---|---|---|
| Estado | Retirado / superseded | Generacion actual | Release verificada |
| Formato | GGUF | GGUF | no disponible |
| Parametros | no disponible | 35B totales, 3B activos (por el nombre) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 (según política de la organizacion) | Apache-2.0 |
| Uso recomendado | No recomendado | Inferencia GGUF actual | Verificacion con eval_report.json |

Como alternativas de la misma categoria (artefactos GGUF de terceros) pueden citarse distribuciones como las de Llama, Qwen o Mistral en GGUF, pero no se dispone de datos de comparacion en la informacion proporcionada: no disponible.

## Limitaciones y advertencias
- Estado retirado: la model card indica que el repositorio es legacy, que los artefactos GGUF de terceros sin marca se han eliminado y que las releases canonicas son otras.
- Integridad de artefactos: al tratarse de un staging heredado con artefactos de terceros, no hay garantia de que corresponda al modelo Zen LM oficial; se recomienda ignorarlo para inferencia.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluable con la informacion disponible.
- Idioma y contexto: no disponibles.
- Licencia: Apache-2.0 declarada, pero la auditoria de la organizacion sugiere que builds previos de este repo no cumplian su politica de licencia; revisar las releases verificadas antes de uso comercial.
- Consumo de espacio: 604,1 GB en disco para un repositorio retirado.
- Soporte: sin pipeline, sin idiomas declarados y con 1 like y 991 descargas; no hay evidencia de mantenimiento activo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen5-pro-gguf
- Zen 5 (release verificada Apache-2.0): https://huggingface.co/zenlm/zen5
- Zen 6 (MLX): https://huggingface.co/zenlm/zen6-mlx
- Zen 6 Nano: https://huggingface.co/zenlm/zen6-nano
- Zen 7 (GGUF actual): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 (pesos): https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
