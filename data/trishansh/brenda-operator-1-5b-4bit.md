# trishansh/brenda-operator-1.5b-4bit

## Resumen

`brenda-operator-1.5b-4bit` es un modelo de lenguaje causal de 1,54B parámetros derivado de `Qwen/Qwen2.5-1.5B-Instruct` y cuantizado a 4 bits en formato GGUF (`Q4_K_M`) por Trishansh Srivastava, autor individual de un proyecto open source autofinanciado. Su propósito no es la generación de texto general, sino actuar como enrutador de intenciones y despachador de llamadas a herramientas en lenguaje natural dentro de Brenda, un espacio de trabajo de escritorio con IA local.

El modelo se ha afinado específicamente para traducir peticiones en inglés y comandos explícitos con prefijo `@` en llamadas estructuradas a herramientas JSON sobre módulos locales (`@brain`, `@draft`, `@ledger`, `@dag`, `@image`, `@web`). En la arquitectura de tres niveles de Brenda ocupa el nivel 1 (siempre residente), mientras que el razonamiento multi-paso se delega en un modelo de nivel 2 bajo demanda. Su relevancia actual radica en que demuestra un patrón de despliegue local-first: un modelo pequeño y cuantizado que cabe en equipos de consumo y que sirve como capa de enrutamiento de bajo coste antes de invocar modelos mayores.

La ficha se basa exclusivamente en la información publicada en el repositorio de Hugging Face; no se dispone de resultados de benchmarks ni de detalles del conjunto de datos de ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal, familia `qwen2` (derivado de Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 (≈1,54B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `Q4_K_M` (4 bits, GGUF); calibrado con imatrix |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `brenda-operator-1.5b-q4_k_m.gguf`, ≈1,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer causal denso de la familia `qwen2` con 1,54B parámetros, y ha sido ajustado para enrutamiento de intenciones y llamadas a herramientas estructuradas. Posteriormente se cuantizó a `Q4_K_M` en GGUF, con calibración mediante imatrix, para inferencia local de baja latencia con `llama.cpp` y `llama-server`.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones arquitectónicas propias: las capacidades de llamada a herramientas provienen del ajuste sobre el modelo base, no de cambios estructurales. El autor declara que el modelo se ejecuta en `llama-server` enlazado estrictamente a `127.0.0.1:8180` y que todas las llamadas que mutan estado pasan por un kernel de seguridad determinista en FastAPI (`127.0.0.1:18765`) con seguimiento de contaminación (taint tracking), confirmación en dos fases con TTL de 300 s y comprobaciones de hash TOCTOU.

## Capacidades

- Generación de texto en inglés y clasificación de intenciones a partir de peticiones en lenguaje natural.
- Llamada a herramientas y funciones con salida JSON estructurada (`tool-calling`, `function-calling`).
- Enrutamiento de comandos explícitos con prefijo `@` hacia módulos locales: `@brain` (RAG híbrido), `@draft` (estudio de documentos TipTap), `@ledger` (tablas SQL protegidas), `@dag` (grafos de flujo de trabajo visuales), `@image` (generación de imágenes local) y `@web`.
- Soporte de flujos de agente de un solo paso: propone la llamada a herramienta, pero el razonamiento multi-paso se delega en un modelo de nivel 2 (`Qwen3-4B` en el perfil de 16 GB).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio, modo de pensamiento ni etiquetas think.

## Casos de uso

- Enrutamiento de intenciones en asistentes de escritorio locales: cada petición del usuario pasa por este modelo antes de proponer cualquier acción; su tamaño de 1,54B y su cuantización a 4 bits permiten mantenerlo residente en memoria junto a otros componentes.
- Despacho de comandos estructurados en aplicaciones con múltiples módulos: traduce frases como solicitudes de borrador o consultas a tablas SQL en llamadas JSON a herramientas concretas, lo que simplifica la interfaz de usuario.
- Clasificación de comandos `@` en entornos de línea de comandos o editores: el modelo reconoce el prefijo y selecciona el módulo destino sin necesidad de un analizador sintáctico ad hoc.
- Capa de preprocesado en pipelines de agentes: al ser un modelo pequeño, puede filtrar y etiquetar peticiones antes de invocar un modelo mayor, reduciendo el coste computacional en consultas triviales.
- Automatización de flujos de trabajo visuales: genera las llamadas necesarias para crear o modificar nodos en un grafo DAG local a partir de instrucciones en lenguaje natural.
- Prototipado de interfaces de voz o texto en local: al ejecutarse con `llama.cpp` sobre CPU o Apple Silicon, sirve para demostraciones offline sin dependencia de la nube.
- Validación de esquemas en sistemas con confirmación humana: el modelo propone la llamada y un kernel determinista valida el esquema y exige aprobación antes de escribir en disco o SQLite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,65 GB para el archivo GGUF `Q4_K_M`, más la sobrecarga de la ventana de contexto y del runtime de `llama.cpp`; el autor no publica cifras exactas de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona Apple Silicon y equipos locales equivalentes de CPU/GPU.
- Cabe en GPU de consumo: sí, por el tamaño del archivo (≈1,65 GB), es compatible con GPUs de gama de entrada y media con al menos 4 GB de VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-server` o `llama-cli`), con enlace a `127.0.0.1:8180` en el despliegue de Brenda; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `trishansh/brenda-operator-1.5b-4bit` | 1,54B | No disponible | Enrutamiento de herramientas y comandos, GGUF Q4_K_M | Apache 2.0 | Hugging Face (GGUF) |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,54B | No disponible en esta ficha | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| `Qwen3-4B` (mencionado como nivel 2 en Brenda) | 4B | 16k (según la model card) | Razonamiento multi-paso | No disponible en esta ficha | Uso local en Brenda |

La comparativa se limita a los modelos citados en la documentación del autor; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Hereda sesgos, cortes de conocimiento y particularidades lingüísticas de `Qwen/Qwen2.5-1.5B-Instruct`.
- La cuantización `Q4_K_M` reduce la huella de memoria y mejora la velocidad a costa de una pequeña pérdida de precisión numérica frente a `bf16`/`fp16`.
- En prompts ambiguos, con cláusulas múltiples o argumentos anidados, puede enrutar mal la herramienta o generar JSON malformado si no se valida contra un esquema estricto.
- Expuesto a inyección de prompts a través de documentos recuperados (RAG), contenido web o cargas MCP; el modelo por sí solo no distingue intención legítima de instrucciones inyectadas.
- No debe conectarse su salida directamente a ejecución de shell, escritura en disco, operaciones SQL de escritura ni peticiones HTTP externas sin validación determinista y aprobación humana.
- No apto para razonamiento extenso, investigación abierta, programación compleja ni recuperación factual exhaustiva.
- No destinado a decisiones de alto riesgo (médicas, legales, financieras) sin revisión humana cualificada.
- El modelo no constituye por sí mismo una frontera de seguridad; el aislamiento depende del kernel FastAPI que lo rodea.
- Idioma limitado al inglés.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda mantener las salvaguardas descritas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/trishansh/brenda-operator-1.5b-4bit
- Descarga directa del GGUF (rama `main`): https://huggingface.co/trishansh/brenda-operator-1.5b-4bit/resolve/main/brenda-operator-1.5b-q4_k_m.gguf
- Descarga directa del GGUF (commit fijado): https://huggingface.co/trishansh/brenda-operator-1.5b-4bit/resolve/0499798cb62d79c6e74ccfbd1afdb7e74341b17c/brenda-operator-1.5b-q4_k_m.gguf
- Sitio del proyecto y portafolio del autor: https://bytrish.me
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Referencia arXiv citada en las etiquetas: arxiv:1910.09700
