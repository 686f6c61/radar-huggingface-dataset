# superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la familia de cuantizaciones dinámicas GGUF publicada por SuperBolt Labs a partir del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo original es un multimodal de tipo imagen-texto-a-texto con arquitectura MoE, 95.192.439.439 parámetros totales y, por la nomenclatura A7B, unos 7.000 millones de parámetros activos por token; está pensado para cargas conversacionales y agenticas con entrada de imagen y de texto.

Lo relevante de esta release es el método de cuantización: SuperBolt aplica su técnica propietaria "SuperBolt Dynamic" junto con un análisis de sensibilidad por capas denominado Model X-Ray v2, evaluando la fidelidad frente al profesor nativo MXFP4-BF16 (54,04 GiB) mediante KL-divergence de cinco dominios. Según la model card, cuatro niveles superan la puerta de lanzamiento de 0,20 nats de KLD (SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS y SB-Q2_K_XL), mientras que SB-IQ2_M (0,65650 nats) queda retenido. La publicación incluye además compañeros multimodales (proyector de visión mmproj y módulo MTP de decodificación especulativa) en BF16 nativo.

La ficha corresponde a una release con 31.136 descargas y un repositorio de 310,5 GB que empaqueta los distintos niveles de cuantización y archivos auxiliares. La licencia aplicable es mistral-5-ecosystem-open-weight-license, con atribución a Mistral (2026) tal como figura en el LICENSE.md incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto-a-texto; incluye módulo MTP de decodificación especulativa |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (según la nomenclatura A7B; no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SuperBolt Dynamic GGUF: SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL (SB-IQ2_M retenido); profesor nativo MXFP4-BF16 de 54,04 GiB; compañeros mmproj y mtp en BF16 nativo (7,91 GiB) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (eticiqueta "other" en el Hub, con LICENSE.md incluido) |
| Formato de pesos | GGUF (llama.cpp), incluye archivos `mmproj-*.gguf` y `mtp-*.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos (MoE) de Mistral, con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token según la denominación A7B. La ficha del modelo cuantizado no documenta número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO; únicamente se referencia el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La entrada incluye imagen y texto (pipeline image-text-to-text) y el modelo dispone de un módulo MTP (multi-token prediction) que se utiliza para decodificación especulativa en llama.cpp.

La innovación destacada es el proceso de cuantización de SuperBolt Labs: análisis de sensibilidad por capa sobre los 40 bloques GGUF (Model X-Ray v2) y asignación dinámica de precisión por bloque. La evaluación de fidelidad se realiza con KL-divergence de cinco dominios y agreement top-1 frente al profesor MXFP4-BF16 de 54,04 GiB, con una puerta de lanzamiento de 0,20 nats. Se publican tablas de velocidad medidas (prefill, decode y aceptación MTP en 7 dominios), memoria de pesos por checkpoint y capacidad de contexto para Q8_0 según emparejamiento de hardware, así como benchmarks agenticos comparando la referencia BF16 con SB-IQ4_XS.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (image-text-to-text).
- Razonamiento y conversación multi-turno para uso conversacional.
- Integración con llama.cpp y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Decodificación especulativa mediante módulo MTP dedicado.
- Uso en flujos agenticos: la model card publica benchmarks agenticos y trayectorias reproducibles, lo que indica soporte para tareas multi-paso y tool calling, aunque el detalle de function calling no aparece documentado explícitamente.
- Capacidades multilingües: no disponible (el Hub no especifica idiomas).

## Casos de uso

- Inferencia local multimodal en equipos con GPU de consumo: los niveles de cuantización de 2 a 4 bits permiten ejecutar un MoE de 95B totales con ~7B activos mediante llama.cpp, manteniendo la calidad medida por KLD dentro de la puerta de 0,20 nats en varios niveles.
- Atención al cliente con imagen: el modelo procesa texto e imagen en la misma conversación, adecuado para chatbots de soporte que reciben capturas de pantalla, etiquetas o documentos escaneados.
- Agentes con llamadas a herramientas: la publicación incluye benchmarks agenticos y trayectorias reproducibles del SB-IQ4_XS frente a BF16, lo que permite desplegar agentes en modo conversacional compatible con endpoints y validar el impacto de la cuantización en tareas multi-paso.
- Documentación y extracción de información de imágenes: análisis de formularios, facturas o capturas con salida textual, aprovechando el proyector de visión mmproj en BF16 nativo.
- Despliegue en entornos con presupuesto de VRAM ajustado: la familia de cuatro niveles cuantizados permite elegir el compromiso memoria-fidelidad (por ejemplo SB-Q2_K_XL para máxima contención o SB-IQ4_XS para mayor calidad) sin cambiar de modelo.
- Investigación y evaluación de cuantización: la release sirve como referencia metodológica para reproducir KLD de cinco dominios, análisis X-Ray por capa y tablas de aceptación MTP, con scripts de reproducción en el repositorio de evals.
- Generación asistida con decodificación especulativa: el módulo MTP incluido acelera la decodificación en llama.cpp, útil en producción con latencia crítica.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) como puntuaciones numéricas legibles; en su lugar incluye gráficos de:
- Benchmarks agenticos comparando BF16 de referencia frente a SuperBolt SB-IQ4_XS.
- Fidelidad KLD y agreement top-1 por nivel y por dominio (vegas/heatmaps de cinco dominios).
- Curva Pareto KLD frente a tamaño del checkpoint (X-Ray v2 frente a X-Ray v1).
- Velocidad medida de prefill, decode y aceptación MTP en siete dominios.
- Memoria de pesos por checkpoint y emparejamiento de hardware con capacidad de contexto Q8_0.

Los valores numéricos concretos de esos gráficos no se recogen como texto en la información proporcionada. Sí se documenta que la puerta de lanzamiento es de 0,20 nats de KLD de cinco dominios y que SB-IQ2_M obtiene 0,65650 nats, por lo que queda retenido.

No se han publicado resultados de benchmarks en la información disponible más allá de estos indicadores de fidelidad y velocidad.

## Requisitos de hardware

- VRAM estimada: el profesor native MXFP4-BF16 ocupa 54,04 GiB de pesos; los niveles SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS y SB-Q2_K_XL reducen sustancialmente el tamaño de checkpoint (la model card incluye un gráfico de memoria frente a tamaño), pero los valores numéricos por nivel no están en la información textual disponible. Los compañeros mmproj y mtp en BF16 nativo suman 7,91 GiB.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño de pesos, encaja razonablemente en GPUs de datacenter (A100 80GB, H100 80GB) y en configuraciones multi-GPU o con descarga a CPU. El gráfico de emparejamiento de hardware de la model card detalla la capacidad de contexto Q8_0 por configuración, pero los valores no se recogen como texto.
- GPU de consumo: no se indica explícitamente si cabe en RTX 4090/3090; la existencia de niveles de 2 y 3 bits sugiere que es viable en GPU de 24 GB con descarga parcial de capas a RAM o en configuraciones con más VRAM, pero no es un dato confirmado.
- Opciones de despliegue: llama.cpp (biblioteca declarada gguf), y etiqueta endpoints_compatible en el Hub; no se documentan vLLM, TGI u Ollama de forma explícita.
- Latencia y throughput: se publica un gráfico de velocidad medida (prefill, decode y aceptación MTP en 7 dominios) y una tabla asociada, pero los números concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (esta ficha) | 95,19B totales, ~7B activos | No disponible | KLD dentro de 0,20 nats en 4 niveles; benchmarks agenticos publicados vs BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF en llama.cpp |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,19B totales, ~7B activos | No disponible | Referencia original | Licencia de Mistral (no especificada aquí) | Hugging Face |
| Profesor nativo MXFP4-BF16 GGUF | 95,19B totales | No disponible | Referencia de fidelidad (54,04 GiB) | Derivada; ver LICENSE.md | Incluido en la release |

No se dispone de datos en la información proporcionada para comparar con modelos de otros fabricantes de tamaño o tarea equivalente.

## Limitaciones y advertencias

- Riesgo de cuantización: los niveles de menor precisión (SB-IQ3_XXS, SB-Q2_K_XL) degradan la fidelidad; SB-IQ2_M no superó la puerta de 0,20 nats (0,65650 nats) y está retenido, por lo que no debe usarse como referencia de calidad.
- Sesgos: no documentados en la información proporcionada; al derivar de un modelo Mistral de uso general, se aplican los sesgos típicos de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: no cuantificado específicamente para esta release; los benchmarks publicados son de fidelidad frente al profesor y agenticos, no de tasas de alucinación.
- Idiomas y contexto: no disponibles en la información proporcionada; conviene verificar la model card del modelo base antes de asumir cobertura multilingüe o longitudes de contexto concretas.
- Licencia: mistral-5-ecosystem-open-weight-license no es una licencia abierta estándar; revisa el LICENSE.md incluido para restricciones de uso comercial, redistribución y atribución (SuperBolt señala atribución a Mistral, 2026).
- Estado de la release: el repositorio está etiquetado como "Preview" y el modelo base también; la API y las arquitecturas auxiliares (mmproj, mtp) pueden cambiar entre versiones.
- Repositorio de 310,5 GB: aloja múltiples niveles de cuantización y compañeros; descargar solo los archivos necesarios, no el repositorio completo.
- Los gráficos de rendimiento y memoria de la model card no presentan valores numéricos en el texto extraído; no deben citarse cifras no verificadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de evaluaciones y scripts de reproducción: https://github.com/superbolt-labs/evals
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
- Recursos gráficos (selector de tema en el repositorio): `assets/agentic_benchmarks_*.png`, `assets/overview_*.png`, `assets/fidelity_*.png`, `assets/pareto_*.png`, `assets/speed_*.png`, `assets/memory_*.png`, `assets/hardware_pairing_*.png`, `assets/xray_*.png`, `assets/domain_kld_*.png`, `assets/domain_top1_*.png`, `assets/companions_*.png`
