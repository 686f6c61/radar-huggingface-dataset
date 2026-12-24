# webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b

## Resumen

WebBrain-Granite-4.0-H-Tiny-REAP50 (3.9B-A1B, 32 expertos) es una especializacion del modelo IBM Granite 4.0 H-Tiny orientada a automatizacion de navegador y tool calling, desarrollada por WebBrain (version v4). Parte de una arquitectura hibrida de 36 capas Mamba-2 y 4 capas de atencion con bloques MoE, y aplica una poda de expertos REAP del 50 % (de 64 a 32 expertos) calibrada con trazas reales de agentes de navegador en lugar de con datos matematicos.

El modelo resuelve la perdida de capacidad de grounding sobre arboles de accesibilidad DOM muy largos que sufren las podas REAP genericas: mantiene el 100 % de la precision de grounding de la version sin podar en evaluaciones Long-DOM y reduce el espacio en disco y VRAM un 43,4 % respecto al modelo base. Con 3.917.172.288 parametros totales y unos 1B activos, el checkpoint se distribuye en safetensors (BF16 fusionado), con cuantizaciones GGUF compatibles con `llama.cpp`.

Su relevancia ahora radica en que demuestra que una poda calibrada por dominio permite ejecutar un agente de navegador de contexto largo en una GPU de consumo de 8 GB con latencias de primer token en torno a 1 segundo, manteniendo un rendimiento competitivo en tool calling de proposito general (BFCL v4: 66,50 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (tipo `granitemoehybrid`: 36 capas Mamba-2 y 4 capas de atencion, con capas MoE) |
| Parametros totales | 3.917.172.288 (~3,9B) |
| Parametros activos | ~1B (variante A1B) |
| Longitud de contexto | 64K tokens (entrenado hasta 10.240 tokens, generaliza zero-shot a 32K y 64K) |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M de 2,39 GB); checkpoint principal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado); GGUF mediante repositorios derivados |
| Numero de expertos | 32 (tras poda REAP del 50 %, partiendo de 64) |
| Modelo base | ibm-granite/granite-4.0-h-tiny |
| Libreria / pipeline | transformers, text-generation |

## Arquitectura y entrenamiento

La arquitectura hereda el diseno `granitemoehybrid` de Granite 4.0 H-Tiny: una mezcla de capas Mamba-2 (modelos de espacio de estados) y capas de atencion, combinadas con capas MoE. Originalmente con 64 expertos, el modelo ha sido sometido a una poda REAP del 50 % hasta 32 expertos. La diferencia clave respecto a la poda estandar (`amd/granite-4.0-h-tiny-reap-50-llmcompressor`) es la recalibracion: en lugar de saliencia derivada de datos matematicos, se usa saliencia de activacion ponderada por frecuencia (`S_j = sum_t g_j(t) * ||f_j(t)||_2`, denominada `wb-reap50-sum`) calculada sobre 160 trazas de agente de navegador WebBrain, Long-DOM disjunto y function calling general (195.800 tokens). El solapamiento medio por capa con la mascara de AMD es solo de Jaccard 0,472 (~11,5 expertos distintos por capa en 40 capas). Los indices de expertos retenidos se publican en `retained_experts.json`.

El ajuste posterior (`v4`) se realizo sobre 2.834 ejemplos de entrenamiento y 83 de validacion con longitud maxima de 10.240 tokens: 434 turnos reales multi-turno con `ref_id` (incluyendo siempre el turno de observacion con el `ref_id` correcto), 1.150 turnos de agente WebBrain con distribucion natural (35 % con menus completos de 46-50 herramientas), 500 trazas sinteticas Long-DOM disjuntas (50 % con etiquetas de contenido no confiable de pagina y 50 % en formato JSON escapado) y 750 trazas balanceadas de function calling no BFCL (250 llamadas simples, 250 llamadas paralelas de 2 a 4 herramientas y 250 casos de abstención por irrelevancia o argumentos ausentes). El conjunto se declara estrictamente disjunto de `bfcl_v4_single_400`, los shards de validacion de `webbrain-compass-v3`, `long_dom_eval` y `sft-test.jsonl` (0 solapamientos de `splitGroupHash` o prompts).

## Capacidades

- Generacion de texto y razonamiento conversacional en multi-turno.
- Tool calling y function calling, tanto llamadas simples como llamadas paralelas de 2 a 4 herramientas y abstención ante peticiones irrelevantes o argumentos ausentes.
- Uso de agentes de navegador: acciones como `click_ax`, `set_field`, `type_ax`, `get_accessibility_tree`, `done`, `navigate` y `clarify`.
- Grounding en arboles de accesibilidad DOM largos mediante identificadores `ref_id` opacos de 13 digitos, con capacidad declarada zero-shot hasta 32K y 64K tokens.
- Soporte de menus amplios de herramientas (46-50 herramientas en el mismo prompt).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Automatizacion de navegador multi-turno: el modelo ejecuta acciones sobre el arbol de accesibilidad (clic, relleno de formularios, navegacion) manteniendo el `ref_id` correcto en episodios largos, gracias a su grounding en 32K-64K tokens y su bajo porcentaje de identificadores alucinados en las pruebas del autor.
- Agentes de escritorio o web en entornos con recursos limitados: con 2,39 GB en Q4_K_M y 5,35 GB de VRAM a 32K de contexto, cabe en una GPU de consumo de 8 GB, lo que permite desplegar el agente en portatiles o equipos de desarrollo.
- Pipelines de automatizacion de pruebas E2E sobre interfaces web: el modelo interpreta el DOM accesible y emite acciones concretas, y puede integrarse en flujos de CI para ejecutar comprobaciones funcionales sobre paginas con estructuras complejas.
- Asistentes con function calling en produccion: por su compatibilidad con menús de decenas de herramientas y su manejo de llamadas paralelas, encaja en orquestadores que enrutan peticiones a APIs internas.
- Agentes RAG y busqueda sobre documentos: el contexto de 64K tolera documentos extensos con formato JSON escapado o contenido no confiable etiquetado, y la abstención ante datos ausentes reduce llamadas erroneas a herramientas.
- Simulacion y evaluacion de agentes: el modelo puede servir como baseline o componente de entornos de evaluacion de agentes de navegador, dado que expone los indices de expertos retenidos y la receta de calibracion.
- Despliegue de bajo coste en CPU o GPU integrada: la variante Q4_K_M de 2,39 GB es compatible con `llama.cpp`, lo que facilita inferencia local sin GPU dedicada, aunque el rendimiento real en esos entornos no se reporta.

## Benchmarks y rendimiento

Resultados reportados por el autor con particiones estrictamente sin fuga, sobre RTX 5090 CUDA con `llama.cpp` b13361 y cuantizacion Q4_K_M:

| Modelo | Formato / tamano | BFCL v4 (400) | Long-DOM QF (2K-32K) | Long-DOM DF (2K-32K) | Long-DOM QF 64K | Real WebBrain ToolAcc (177) | Real WebBrain Ref (34) | TTFA real |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | Q4_K_M - 4,23 GB | 72,00 % | 94,4 % (32K: 88,9 %) | 66,7 % | 83,3 % (3,87 s) | 47,46 % | 20,6 % | 969 ms |
| **WebBrain-Granite-4.0-H-Tiny-REAP50 (32e, v4)** | Q4_K_M - 2,39 GB | 66,50 % | 95,8 % (32K: 94,4 %) | 79,2 % | 77,8 % (4,12 s) | 40,11 % | 14,7 % | 1.016 ms |
| IBM Granite 4.0 H-Tiny Base (64e) | Q4_K_M - 4,23 GB | 72,75 % | 50,0 % (32K: 44,4 %) | 20,8 % | 22,2 % (3,85 s) | 31,07 % | 8,8 % | 1.058 ms |
| AMD Granite 4.0 H-Tiny REAP-50 (calibrado en matematicas, 32e) | Q4_K_M - 2,39 GB | 58,50 % | 29,2 % (32K: 22,2 %) | 12,5 % | no disponible | no disponible | no disponible | no disponible |
| WebBrain-REAP-50 `sum` (zero-shot, sin SFT, 32e) | Q4_K_M - 2,39 GB | 66,50 % | 50,0 % (32K: 44,4 %) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-4B (sin modo thinking, referencia) | Q4_K_M - 2,62 GB | 75,50 % | 98,6 % (32K: 94,4 %) | 77,8 % | 61,1 % (6,93 s) | 39,55 % | 44,1 % | 1.985 ms |
| WebBrain-LingLoop-2 (8B-A1,3B, referencia) | Q4_K_M - 4,85 GB | 70,00 % | 65,3 % (32K: 33,3 %) | 66,7 % | no disponible | 28,81 % | 26,5 % | 3.936 ms |

Notas del autor: en DOM de 64K (172K caracteres), el tokenizador de Granite codifica el mismo arbol de accesibilidad en 63,5K tokens frente a 87,1K de Qwen3.5-4B (+37,3 %), lo que se traduce en un TTFA 1,8 veces menor (~3,9 s frente a 6,93 s). En el caso de Qwen3.5-4B a 64K el resultado aparece marcado con asterisco en la fuente.

## Requisitos de hardware

- Inferencia en BF16 (checkpoint safetensors): el repositorio ocupa 7,8 GB; se requiere aproximadamente esa cifra de VRAM o memoria unificada, mas overhead de contexto KV/SSM.
- Inferencia en GGUF Q4_K_M: el fichero pesa 2,39 GB y, segun el autor, ocupa 5,35 GB de VRAM con 32K de contexto.
- GPU de consumo: cabe integramente en una GPU de 8 GB con la cuantizacion Q4_K_M (a 32K de contexto). El prefill medido en una RTX 5090 CUDA alcanza 15,6K-17,0K tok/s a 32K-64K.
- GPU de datacenter: no se reportan mediciones en A100, H100 u otras.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`, `torch_dtype=torch.bfloat16`), `llama.cpp`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionada. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 147-175 tok/s de prefill con Q4_K_M en el modelo REAP-50 (medido por el autor); TTFA real en WebBrain de 1.016 ms frente a 1.985 ms de Qwen3.5-4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-Granite-4.0-H-Tiny-REAP50 | 3,9B totales / ~1B activos | 64K | BFCL v4 66,50 %; Long-DOM QF 32K 94,4 %; TTFA real 1.016 ms | Apache 2.0 | Hugging Face (webbrain-one) |
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | ~7B totales / ~1B activos | 64K | BFCL v4 72,00 %; Long-DOM QF 32K 88,9 %; TTFA 969 ms | Apache 2.0 | Hugging Face (webbrain-one) |
| IBM Granite 4.0 H-Tiny Base | 64 expertos (~7B totales) | 64K | BFCL v4 72,75 %; Long-DOM QF 32K 44,4 % | Apache 2.0 | Hugging Face (ibm-granite) |
| AMD Granite 4.0 H-Tiny REAP-50 | 32 expertos (2,39 GB Q4_K_M) | 64K | BFCL v4 58,50 %; Long-DOM QF 32K 22,2 % | Apache 2.0 | Hugging Face (amd) |
| Qwen3.5-4B (referencia, sin thinking) | ~4B | no disponible | BFCL v4 75,50 %; Long-DOM QF 64K 61,1 %; TTFA 1.985 ms | no disponible | Qwen |

Frente a la poda AMD con la misma huella (2,39 GB), este modelo obtiene +8,0 pp en BFCL v4 y +65,2 pp en Long-DOM QF a 32K. Frente a Qwen3.5-4B, cede 9 pp en BFCL v4 y en recuperacion de `ref_id` real (14,7 % frente a 44,1 %), pero supera al modelo Qwen en recuperacion de `ref_id` en el conjunto real de WebBrain con menor TTFA y en Long-DOM QF a 64K.

## Limitaciones y advertencias

- El modelo es una especializacion; en funcion calling general queda por debajo del base de IBM (66,50 % frente a 72,75 % en BFCL v4).
- La tasa de recuperacion de `ref_id` en episodios reales es baja (14,7 %), inferior a Qwen3.5-4B (44,1 %) y a LingLoop-2 (26,5 %).
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- El entrenamiento se limita a 10.240 tokens; el funcionamiento a 32K y 64K depende de generalizacion zero-shot, cuyo margen de error no se detalla.
- No se documentan datos de sesgos ni de seguridad, y la model card no declara conjuntos de idiomas soportados.
- La candidata de llamada a herramientas y las acciones sobre el navegador pueden ejecutar acciones reales sobre la web; es necesario validar en modo sandbox antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que los datos de entrenamiento de las trazas de WebBrain no impongan restricciones adicionales que la card no detalla.
- Los repositorios GGUF derivados estan enlazados parcialmente en la informacion disponible; no se listan todos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Variante 64 expertos BF16: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b
- Adaptador LoRA (r=32): https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-lora
- Poda REAP-50 calibrada en matematicas: https://huggingface.co/amd/granite-4.0-h-tiny-reap-50-llmcompressor
- Repositorio GGUF: enlace no disponible en la informacion proporcionada
- Paper y demos: no disponible en la informacion proporcionada
