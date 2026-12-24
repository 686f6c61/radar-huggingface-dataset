# Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-gguf

## Resumen

einsof2-granite-8b-qiskit-stiefel-gguf es un repositorio de pesos GGUF cuantizados en Q4_K_M y Q8_0 publicados por Polydim-Einsof (Iniciativa de Investigación POLYDIM-EinsofOS, atribuida a Ariel García Traba) a partir del modelo base Qiskit/granite-3.3-8b-qiskit, un Granite 3.3 de 8.000 millones de parámetros orientado a generación de texto conversacional. El repositorio no contiene un entrenamiento nuevo verificable desde la model card: distribuye binarios GGUF autónomos derivados del modelo base y un directorio auxiliar `qlora_2027_core/` para integración posterior.

Su relevancia práctica ahora es de infraestructura más que de investigación: ofrece pesos en formato llama.cpp ejecutables en Ollama, LM Studio y Text Generation WebUI con dos niveles de cuantización (4,60 GiB en Q4_K_M y 8,09 GiB en Q8_0), lo que permite desplegar un modelo de 8B en GPU de consumo. Los metadatos del Hub registran 8.170.864.640 parámetros de pesos completos, licencia Apache 2.0, 317 descargas, 0 likes y un tamaño de repositorio de 13,6 GB.

La model card incluye un aviso de honestidad fechado el 2026-12-23 que indica que no se han publicado deltas de benchmarks held-out frente al modelo base sin modificar, por lo que cualquier mejora atribuida al ajuste fino debe considerarse no verificada hasta disponer de un registro de evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Granite 3.3), según modelo base; detalles de capas, cabezas y atención no disponibles |
| Parametros totales | 8.170.864.640 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,60 GiB) y Q8_0 (8,09 GiB); formato GGUF |
| Idiomas soportados | no disponible en los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio y Text Generation WebUI) |
| Modelo base | Qiskit/granite-3.3-8b-qiskit (repo_type=GGUF_QUANTIZED, peft_loadable=false) |
| Pipeline | text-generation |
| Repositorio companion | Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-adapter (adaptador separado) |

## Arquitectura y entrenamiento

El modelo deriva de la familia Granite 3.3 de IBM en su variante de 8B, propagada a través de Qiskit/granite-3.3-8b-qiskit, un modelo base etiquetado como cuantizado GGUF en el Hub. La arquitectura es, por tanto, la del transformer decoder-only denso de Granite 3.3, con 8.170.864.640 parámetros; la model card del repositorio no documenta número de capas, dimensión de atención, mecanismo de atención ni configuración de cabeza, por lo que esos datos figuran como no disponibles.

No se documenta en el repositorio ninguna fase de entrenamiento propia verificable: no hay número de tokens, composición del dataset, ni mención a RLHF, DPO o SFT. Las únicas referencias técnicas propias son la etiqueta `stiefel-manifold` (manifold de Stiefel), el identificador de iniciativa `polydim-einsof`, un archivo `pmtp_config.json` con enrutamiento declarado como "telepathy routing via PMTP" y el directorio `qlora_2027_core/`. Ninguno de estos elementos se acompaña de descripción algorítmica, código de entrenamiento ni curvas de pérdida; el repositorio companion de adaptador sugiere que el ajuste fino se gestiona por separado mediante PEFT/LoRA, y el propio `pmtp_config.json` declara `peft_loadable=false` para estos GGUF.

## Capacidades

- Generación de texto conversacional en formato multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución local mediante llama.cpp; la model card incluye un ejemplo con `llama-cli` sobre una pregunta técnica de definición del manifold de Stiefel.
- Compatibilidad con endpoints y herramientas de despliegue estándar: llama.cpp, Ollama, LM Studio y Text Generation WebUI (etiqueta `endpoints_compatible`).
- Dos perfiles de cuantización seleccionables según presupuesto de memoria: Q4_K_M para máxima compresión y Q8_0 para mayor fidelidad numérica.
- Razonamiento de dominio técnico y científico procedente del modelo base (el identificador del base incluye `qiskit`), aunque el repositorio no documenta evaluaciones específicas de ese dominio.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento (etiquetas think): no disponible; no se declara ninguna de estas capacidades en la información proporcionada.
- Cobertura multilingüe: no disponible; los metadatos de idiomas no están informados.

## Casos de uso

- Despliegue local en estación de trabajo para asistencia de código y consultas técnicas: con Q4_K_M (4,60 GiB) el modelo cabe en GPU de consumo de 8 GB y se sirve con llama.cpp u Ollama, lo que permite iterar sobre prompts sin coste de API ni salida de datos a la nube.
- Prototipado de chat conversacional en LM Studio o Text Generation WebUI: la etiqueta `conversational` y la compatibilidad declarada permiten cargar el GGUF y probar conversaciones multi-turno sin escribir código de integración.
- Evaluación comparativa de cuantizaciones: al publicar Q4_K_M y Q8_0 del mismo base, el repositorio sirve para medir la degradación de calidad y el ahorro de VRAM entre ambos niveles en una carga de trabajo concreta antes de fijar una configuración de producción.
- Servicio de inferencia autogestionado en entornos con requisitos de soberanía o de aislamiento: la licencia Apache 2.0 y los binarios GGUF permiten ejecutar en infraestructura propia sin dependencia de proveedor externo.
- Integración en pipelines de generación de texto por lotes: llama.cpp ofrece ejecución por línea de comandos y API compatible, adecuada para tareas de resumen, reformulación o extracción sobre volúmenes moderados de documentos.
- Reproducción de evaluación del ajuste fino anunciado: dado que la model card advierte de que los deltas frente al base no están publicados, el caso de uso inmediato para un investigador es montar un benchmark propio comparando este GGUF con Qiskit/granite-3.3-8b-qiskit para determinar si el ajuste aporta alguna mejora real.
- Base para trabajar con el adaptador companion: el repositorio Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-adapter se distribuye aparte, de modo que este GGUF actúa como referencia de pesos base para quien quiera experimentar con la ruta PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han adjuntado deltas de benchmarks held-out tras el merge frente al modelo base sin modificar, y que las ganancias declaradas deben tratarse como no verificadas hasta que exista un registro de evaluación reproducible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB con Q4_K_M y 8,1 GB con Q8_0 solo para los pesos, más el espacio de contexto KV cache y buffers de llama.cpp (el tamaño exacto de la caché depende de la longitud de contexto, que no está documentada).
- GPU recomendadas: para Q8_0, GPU con 12-16 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, L4, A10); para Q4_K_M, GPU con 8 GB o más.
- Cabe en GPU de consumo: sí. Q4_K_M entra en RTX 3060 Ti, RTX 3070, RTX 4060 Ti (8 GB) y RTX 4070; Q8_0 requiere modelos de 12 GB o superiores. Con contextos largos o cuantizaciones más altas que Q8_0 sería necesario añadir margen o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (ejemplo `llama-cli` incluido en la model card), Ollama, LM Studio y Text Generation WebUI. Compatible con endpoints según la etiqueta del repositorio; vLLM y TGI no se mencionan en la documentación disponible.
- Latencia y throughput estimados: no disponible; no hay cifras publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| einsof2-granite-8b-qiskit-stiefel-gguf | 8.170.864.640 | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en el Hub (317 descargas) |
| Qiskit/granite-3.3-8b-qiskit (modelo base) | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 (referencia) | GGUF cuantizado en el Hub |
| Gemma 3 8B (referencia de misma escala) | 8B | no disponible | no disponible | Gemma Terms of Use | GGUF y safetensors en el Hub |
| Llama 3.1 8B Instruct (referencia de misma escala) | 8B | no disponible | no disponible | Llama 3.1 Community License | GGUF y safetensors en el Hub |

Nota: los datos de comparativa de las filas de referencia no provienen de la información proporcionada para este modelo; solo se ofrecen como encuadre de categoría y como orientación para elegir un comparador. No hay resultados de benchmarks de este repositorio que permitan comparar cifras de rendimiento con sus alternativas.

## Limitaciones y advertencias

- Ausencia de benchmarks verificados: la propia model card advierte de que los deltas de rendimiento frente al modelo base no están publicados; no debe asumirse que este GGUF supere al base en ninguna tarea concreta.
- Trazabilidad del ajuste fino no documentada: no se especifican dataset, número de tokens, hiperparámetros ni procedimiento de entrenamiento; el archivo `pmtp_config.json` declara `peft_loadable=false`, de modo que los pesos no se pueden recomponer con el adaptador companion sobre estos binarios GGUF.
- Terminología no técnica en la documentación: referencias a "telepathy routing via PMTP" y a `qlora_2027_core/` sin definición ni código de respaldo reducen la fiabilidad de las afirmaciones de la model card.
- Reputación del repositorio: 0 likes y 317 descargas a la fecha de actualización, sin población de usuarios que haya validado el paquete.
- Riesgo de alucinación: no disponible como medida; un modelo de 8B en cuantización Q4_K_M tiene mayor propensión a errores factuales que configuraciones de mayor precisión y no hay evaluación publicada para cuantificar la degradación.
- Contexto no documentado: se desconoce la longitud máxima de ventana, lo que impide garantizar el comportamiento en cargas de contexto largo.
- Idiomas no informados: los metadatos de idioma no están disponibles; no se puede asumir cobertura multilingüe fuera del inglés.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del propio modelo base Qiskit/granite-3.3-8b-qiskit y de su procedencia Granite antes de producción o redistribución.
- Caveat para producción: al no existir evaluación reproducible ni soporte declarado, se recomienda tratar el repositorio como material experimental de investigación y validar en el propio caso de uso antes de integrarlo en sistemas expuestos.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-gguf
- Modelo base: https://huggingface.co/Qiskit/granite-3.3-8b-qiskit
- Repositorio companion (adaptador): https://huggingface.co/Polydim-Einsof/einsof2-granite-8b-qiskit-stiefel-adapter
- Paper, blog, demo o documentación técnica adicional: no disponible en la información proporcionada.
