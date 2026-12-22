# nicomanet/sadie

## Resumen

Sadie (`nicomanet/sadie`) es una receta de despliegue verificada y una línea base de evaluación publicada por NicomaNet Technologies sobre los pesos oficiales de Meta `Muse-Glimmer-1.5-30B-NVFP4`. No se trata de un modelo entrenado o ajustado: el repositorio no publica pesos modificados, sino las revisiones exactas del modelo objetivo y del asistente de decodificación especulativa DFlash-2, el comando `vllm serve` verificado, los valores por defecto de generación y los resultados congelados de una batería de 15 tareas denominada Fidelity Screen v2.

El modelo objetivo es un transformer de 30.000 millones de parámetros cuantizado en NVFP4 (formato de 4 bits de NVIDIA para arquitecturas Blackwell), con el asistente DFlash-2 fijado en la revisión `29586efd3008f8df8f0c6fd573ec283e3cd85e43` para decodificación especulativa. La receta está orientada a la generación de informes regulatorios en inglés en lenguaje claro ("plain-language regulatory brief"), con control de esfuerzo de razonamiento configurable (`medium`, `high`, `xhigh`) y temperatura recomendada de 0.0 para informes fundamentados.

Su relevancia actual es doble: por un lado, documenta una configuración reproducible de servicio de alto rendimiento sobre GPU Blackwell con cuantización NVFP4 y decodificación especulativa; por otro, publica métricas de evaluación deterministas y trazables (190 registros repartidos en tres pistas) que permiten comparar configuraciones de razonamiento de forma auditable. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante interna en la informacion disponible) |
| Parametros totales | 30B (segun el identificador del modelo base `Muse-Glimmer-1.5-30B-NVFP4`) |
| Parametros activos | no disponible |
| Longitud de contexto | 81.920 tokens (valor usado en la configuracion de concurrencia maxima documentada) |
| Tipos de cuantizacion | NVFP4 (pesos y KV cache `nvfp4_swa_fp8`); GGUF disponible mediante enlaces a conversiones de la comunidad |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 para vLLM; GGUF para despliegue local/no Blackwell |
| Libreria | vLLM |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (relacion: quantized) |
| Asistente de decodificacion | DFlash-2, `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` |
| Hardware de referencia | 1x NVIDIA RTX PRO 6000 Blackwell Server Edition (95,03 GiB VRAM) |
| Imagen de contenedor probada | `vllm/vllm-openai@sha256:7c2f42c2f79cecbca77046bd57f0c61c43295b1d7d48cf63148d7b190f49940f` |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta pesos: publica una receta de servicio sobre los pesos oficiales de Meta. El componente técnico central es la combinación de cuantización NVFP4 con decodificación especulativa mediante el asistente DFlash-2. Según la model card, el NVFP4 de Meta está entrenado con QAD (quantization-aware distillation), lo que implica que la cuantización a 4 bits forma parte del proceso de entrenamiento original y no es una conversión posterior a ciegas.

La receta fija revisiones concretas de ambos repositorios upstream para garantizar reproducibilidad: el objetivo en `10be8b0abc62ea899ac715f7d9ad29517b203604` y el asistente en `29586efd3008f8df8f0c6fd573ec283e3cd85e43`. La configuración de servicio expone `reasoning_effort` con tres niveles (`medium`, `high`, `xhigh`), temperatura configurable por petición (0.0 recomendado para informes fundamentados, 1.0 como valor por defecto de Meta para chat general y tareas creativas) y supresión de `bad_words` desactivable. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés orientada a informes regulatorios en lenguaje claro ("plain-language regulatory brief").
- Razonamiento configurable en tres niveles de esfuerzo (`medium`, `high`, `xhigh`), con impacto medido en la calidad de las cuatro puertas de evaluación de cliente.
- Decodificación especulativa con DFlash-2: 3,78 tokens aceptados de cada 15 propuestos por paso, lo que supone 4,78 tokens emitidos por paso en la línea base.
- Servicio compatible con la API OpenAI mediante `vllm serve` y la imagen `vllm/vllm-openai`.
- Control de estilo sin ayudas externas: la evaluación se ejecutó con la supresión de `bad_words` desactivada para medir el cumplimiento estilístico sin asistencia.
- Gestión de caché KV en formato `nvfp4_swa_fp8`, con 1.969.764 tokens de caché KV y concurrencia máxima de 24,04x a 81.920 tokens de contexto.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso de agentes multi-paso.

## Casos de uso

- Generación de informes regulatorios en lenguaje claro: el caso de uso principal de la receta. Con temperatura 0.0 y `reasoning_effort` en `xhigh`, la configuración `DF2-xhigh` obtiene la mejor puntuación de cliente estricta (75,91) y la menor tasa de errores de inversión de fecha (1,0) en las 15 tareas de la batería Fidelity Screen v2.
- Servicio de alto rendimiento en GPU Blackwell: la combinación NVFP4 + DFlash-2 alcanza 233,2 tokens/s de decodificación y 788,3 tokens/s agregados con concurrencia 4, con un coste cálido de 0,0097 USD por informe, lo que la hace adecuada para cargas de generación de documentos largos con presupuesto ajustado.
- Evaluación reproducible de configuraciones de razonamiento: el repositorio publica los resultados congelados de tres niveles de esfuerzo (`medium`, `high`, `xhigh`) con un motor de puntuación determinista (`compute_composite_scores.py`, 9/9 tests unitarios), útil como línea base interna antes de desplegar variantes ajustadas.
- Despliegue en entornos sin Blackwell: el paquete `gguf` enlaza conversiones GGUF y DFlash-2 de la comunidad y oficiales para ejecutar el modelo en GPUs de consumo, con la advertencia de una velocidad de decodificación sustancialmente menor que el servicio nativo NVFP4 con tensor cores.
- Comparación de cohortes de auditoría: las métricas de "Strict KEEP", "Real Kills" y "Flips" permiten comparar configuraciones dentro de la misma cohorte Strict DF2, lo que sirve para seleccionar una configuración líder antes de una evaluación held-out.
- Integración como backend compatible con OpenAI: al servirse con `vllm serve` y la imagen `vllm/vllm-openai`, puede conectarse a clientes que hablen la API de OpenAI sin adaptadores propios, con los valores de generación sobrescribibles por petición.

## Benchmarks y rendimiento

Resultados congelados de Fidelity Screen v2 (15 tareas: 5 NYT + 10 SYN-01), con doble pasada de `global.openai.gpt-6.2-sol` (`high`) y puntuación mediante el motor determinista Track 1 de NicomaNet. Totales reconciliados: 190 registros (24 Track 1, 140 Track 2, 26 Track 3).

| Arm | Estado 4 puertas | Client Strict | Balanced | Triage | Raw / 1k w | Flips | Strict KEEP | Real Kills | Raw Inv. Date | Dashes | Words (15) | Decode tok/s | Agg tok/s (c=4) | Warm $/brief (c=4) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DF2-xhigh` | PASS | 75,91 (#1) | 75,75 (#1) | 76,84 (#1) | 2,94 | 3,5 | 8,0 | 0 | 1,0 | 0 | 16.817 | 233,2 | 788,3 | 0,0097 USD |
| `DF2-high` | PASS | 69,61 (#2) | 71,13 (#2) | 73,99 (#2) | 3,28 | 8,5 | 13,5 | 0 | 1,0 | 0 | 17.079 | 231,3 | 738,6 | 0,0087 USD |
| `DF2-medium` | FAIL (G2, G4) | 59,42 | 64,51 | 72,59 | 3,83 | 13,0 | 18,0 | 0 | 0,0 | 32 | 15.410 | 272,3 | 911,6 | 0,0026 USD |

Comparación con el predecesor archivado `nicomanet/sadie-preview` (base `google/gemma-4-e4b-it`): v1.3 con razonamiento desactivado puntuó 10,29 raw/1k w (30,5 flips); v1.3 con razonamiento activado puntuó 9,13 raw/1k w (24,5 flips). Ambas configuraciones fallan las puertas de cliente G2 y G4 (la model card advierte de que `bad_words_on` difirió entre esas dos ejecuciones).

Métricas de servicio medidas en RTX PRO 6000 Blackwell: aceptación del borrador DFlash-2 de 3,78 tokens aceptados de 15 propuestos por paso (4,78 emitidos por paso); inicialización en caliente del motor de 233,43 s; arranque en frío completo (incluyendo descarga y CUDA graphs) de 380,2 s; caché KV de 1.969.764 tokens con `--kv-cache-dtype nvfp4_swa_fp8` y concurrencia máxima de 24,04x a 81.920 de contexto.

## Requisitos de hardware

- VRAM de referencia: 95,03 GiB en 1x NVIDIA RTX PRO 6000 Blackwell Server Edition, configuración sobre la que se probó la receta.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition para el servicio nativo NVFP4 + DFlash-2 con tensor cores. No se documentan pruebas en A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: el paquete `gguf` enlaza conversiones GGUF y DFlash-2 para despliegue local, pero la model card advierte de una velocidad de decodificación sustancialmente menor que el servicio nativo Blackwell; no se especifican modelos concretos de GPU de consumo compatibles.
- Opciones de despliegue: `vllm serve` mediante el script `nvfp4-dflash2/serve_vllm.sh` (con todos los valores por defecto sobrescribibles por variables de entorno) y la imagen `vllm/vllm-openai`; para entornos no Blackwell, conversiones GGUF mediante el paquete `gguf/README.md`. No se mencionan Ollama, TGI ni llama.cpp en la información disponible.
- Ajuste de concurrencia: se recomienda `--max-num-seqs 64` para mantener margen de seguridad frente al fallo IMA del issue `#75912` de vLLM.
- Rendimiento medido: 233,2 tokens/s de decodificación y 788,3 tokens/s agregados con concurrencia 4 en la configuración `DF2-xhigh`; 272,3 tokens/s de decodificación y 911,6 tokens/s agregados en `DF2-medium`.
- Tiempos de arranque: 233,43 s de inicialización en caliente del motor y 380,2 s de arranque en frío completo incluyendo descarga y CUDA graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `nicomanet/sadie` v1.0 | 30B (base `Muse-Glimmer-1.5-30B-NVFP4`) | 81.920 tokens | Receta de servicio NVFP4 + DFlash-2 sobre pesos Meta | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 30B | no disponible | Pesos objetivo oficiales de Meta, cuantizados NVFP4 con QAD | Apache 2.0 | Hugging Face (upstream) |
| `nicomanet/sadie-preview` | no disponible (base `google/gemma-4-e4b-it`) | no disponible | Predecesor archivado, distinto modelo base | no disponible | Hugging Face (archivado) |

La diferencia práctica entre Sadie v1.0 y el modelo base de Meta no está en los pesos, que son idénticos, sino en la receta de servicio verificada, los valores de generación documentados y las métricas de evaluación publicadas. Frente a `sadie-preview`, Sadie v1.0 cambia de modelo base (de `gemma-4-e4b-it` a `Muse-Glimmer-1.5-30B-NVFP4`) y pasa de fallar las puertas G2 y G4 a superarlas en las configuraciones `DF2-xhigh` y `DF2-high`, con una mejora de 10,29 a 2,94 en raw/1k w y de 30,5 a 3,5 en flips.

## Limitaciones y advertencias

- La evaluación es una única ejecución de 15 tareas: la model card la considera suficiente para seleccionar una configuración líder, no como un SLA de producción. Recomienda una evaluación held-out fresca antes de cualquier despliegue con clientes sin supervisión.
- Exceso de longitud: `DF2-xhigh` produce una media de aproximadamente 1.121 palabras por informe (16.817 en 15 tareas) frente a un objetivo de unas 667 palabras (unos 10.000 en total), casi el doble de lo previsto.
- Comparabilidad de auditorías: las métricas Strict DF2 KEEP solo deben compararse dentro de la cohorte Strict DF2, no directamente con auditorías manuales anteriores.
- El repositorio no publica pesos modificados; cualquier expectativa de un modelo ajustado no se cumple en v1.0. El ajuste está planificado para v1.1 o como adaptador LoRA Path B sobre esta misma base, con reverificación obligatoria de Fidelity Screen v2 y de la tasa de aceptación de DFlash-2 si se recuantiza a NVFP4.
- Idioma: solo inglés (`en`). No hay soporte multilingüe documentado.
- Licencia Apache 2.0: permite uso comercial, pero se remite a los ficheros `LICENSE` y `NOTICE` del repositorio para las condiciones completas.
- Riesgo de fallo de servicio: la receta advierte del issue `#75912` de vLLM (fallo IMA) y recomienda limitar `--max-num-seqs` a 64.
- En GPUs no Blackwell, el rendimiento de decodificación será sustancialmente menor que en el servicio nativo NVFP4 con tensor cores.
- No se documentan sesgos conocidos ni tasas de alucinación medidas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicomanet/sadie
- Predecesor archivado: https://huggingface.co/nicomanet/sadie-preview
- Modelo base (pesos objetivo): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente de decodificacion especulativa DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Imagen de contenedor vLLM probada: `vllm/vllm-openai@sha256:7c2f42c2f79cecbca77046bd57f0c61c43295b1d7d48cf63148d7b190f49940f`
- Issue de vLLM referenciado en la receta: issue `#75912` (fallo IMA con concurrencia alta)
