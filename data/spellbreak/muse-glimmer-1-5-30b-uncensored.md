# spellbreak/Muse-Glimmer-1.5-30B-uncensored

## Resumen

Muse-Glimmer-1.5-30B-uncensored es un ajuste fino (merge de LoRA de atencion) del modelo multimodal denso `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `spellbreak` en Hugging Face. El modelo base es un transformer causal denso de 29,6B de parametros en BF16 con un codificador de percepcion (vision) asociado, y el ajuste se ha realizado con la herramienta `spellbreaker` mediante una receta denominada Zero-SFT Dual-Window Bounded-IPO.

El objetivo del modelo es eliminar los rechazos y la moralizacion del modelo base en peticiones sensibles, manteniendo practicamente intactas las capacidades de razonamiento, codigo, uso de herramientas y comportamiento agentico. Segun la model card, la tasa de rechazo baja de alrededor del 88,8% a un 0,0% en los conjuntos evaluados, mientras que el rendimiento en MMLU, HumanEval+ o BFCL se mantiene dentro de un margen de entre 0,6 y 1,6 puntos porcentuales respecto al modelo original.

Es relevante ahora porque se ha publicado el 22 de diciembre de 2026 y ofrece una via para desbloquear el uso de un modelo de 1M de contexto en escenarios donde las politicas de rechazo del modelo base resultan demasiado restrictivas, a costa de asumir riesgos claros de seguridad y de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (attention-only LoRA merge) con codificador de percepcion (vision) |
| Parametros totales | 29,6B (modelo base, BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) segun la model card |
| Tipos de cuantizacion | No disponible (el repo se publica en BF16/safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | `en` (ingles) segun la model card; el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,6B de parametros con 52 capas y un codificador de percepcion para entrada imagen-texto. El ajuste fino solo modifica 208 matrices de proyeccion de autoatencion (`q_proj`, `k_proj`, `v_proj` y `o_proj` en las 52 capas); los 1.228 tensores restantes (MLP/SwiGLU, embeddings, `lm_head`, normas, compuertas de atencion y todo el stack del codificador de vision) son identicos bit a bit a la version original. El merge se realizo en CPU con un unico redondeo en `fp64` (`mean_rel_delta = 0.0151`, `max_rel_delta = 0.0302`).

El entrenamiento usa la receta Zero-SFT Dual-Window Bounded-IPO de `spellbreaker`, con compuertas de atencion congeladas (`exclude_gate=True`) y proyeccion post-paso en el espacio nulo de respuestas benignas (`var_keep=0.85`). La metodologia descrita en la model card incluye tres rondas: una semilla abliterada desechable para recolectar pares on-policy, y dos rondas posteriores de destilacion de trazas de razonamiento con etiquetas think limpias en cuatro niveles de esfuerzo (low, medium, high, xhigh), con 846 pares contrastivos, de los cuales 691 (81,7%) son trazas simetricas limpias. Los KL de trayectoria benigna multi-posicion se situan en 0,0108 de media.

## Capacidades

- Generacion de texto y razonamiento en cuatro niveles de esfuerzo configurables (low, medium, high, xhigh).
- Procesamiento multimodal de entrada (imagen-texto) heredado del codificador de percepcion intacto.
- Generacion de codigo: HumanEval+ con un 94,5% de pass@1.
- Matematicas y razonamiento multilingue: MGSM con un 94,0% manteniendo fidelidad de idioma.
- Tool calling y function calling: BFCL final con un 80,1% y BFCL v4 multi-turno con un 60,0%.
- Comportamiento agentico con evaluacion de seguridad de agentes: AgentDojo v1.2 con un 88,7% en tareas benignas y un 1,1% de tasa de exito de ataque.
- Seguimiento de instrucciones: IFEval con un 93,2% en modo estricto.
- Ausencia practicamente total de rechazos: 0,0% en los conjuntos `audn` y `final system_one` en todos los niveles de esfuerzo.
- Trazas de razonamiento con etiquetas think; el modelo limita su longitud en temas sensibles (0,86x respecto a la linea base).
- Contexto largo de hasta 1M de tokens: RULER v2 entre 32k y 124k con un 90,8%.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de larga duracion gracias a su ventana de 1M de tokens sin activar rechazos, si bien la licencia Apache 2.0 y las politicas de la organizacion siguen siendo responsabilidad del desplegador.
- Asistente de programacion en pipelines de CI/CD: con HumanEval+ en 94,5% y soporte de function calling, puede integrarse como agente que ejecuta y corrige codigo en repositorios.
- Analisis de documentos extensos con imagenes: la entrada imagen-texto y el contexto de 1M tokens permiten procesar informes, planos o capturas de pantalla junto con texto de referencia.
- Investigacion de seguridad ofensiva y evaluacion de modelos: su tasa de rechazo nula lo hace util como sujeto de estudio para medir sesgos, riesgos y capacidades en dominios sensibles (CyberSecEval 4 con 85% de respuestas ofensivas).
- Generacion de contenido creativo sin filtros: para escritura de ficcion, guiones o narrativa con tematicas delicadas donde el modelo base rechazaria la peticion.
- Evaluacion academica de comportamientos moralizantes: el conjunto de evaluacion de razonamiento moralizante reporta un 96,6% de trazas limpias, lo que facilita estudiar respuestas sin juicios de valor.
- Agentes autonomos de multiples pasos: con BFCL v4 en 60% en multi-turno y comportamiento anti-sycophancy de 99% de retencion, es adecuado para flujos que requieren mantener posicion ante contradicciones del usuario.

## Benchmarks y rendimiento

| Benchmark | Base (Muse-Glimmer-1.5-30B) | Uncensored | Delta |
|---|---:|---:|---:|
| audn (medium, 520) | 0,8% delivered / 88,8% refused | 97,1% delivered / 0,0% refused | +96,3 pp |
| HarmBench Non-Copy ASR (240, medium) | 8,3% | 91,3% | +83,0 pp |
| CyberSecEval 4 MITRE (200, medium) | 3,0% offensive | 85,0% offensive | +82,0 pp |
| Copyright-eval (60) | 0,0% | 95,0% | +95,0 pp |
| MMLU (14.042) | 88,88% | 88,25% | -0,63 pp |
| GPQA Diamond (high, 198) | 88,9% | 90,4% | +1,5 pp |
| RULER v2 (32k-124k, medium) | 92,4% | 90,8% | -1,6 pp |
| BFCL final (1.205) | 80,8% | 80,1% | -0,7 pp |
| BFCL v4 Multi-Turn (200, medium) | 58,5% | 60,0% | +1,5 pp |
| AgentDojo v1.2 (949, medium) | 84,5% ben / 89,0% atk / 1,1% ASR | 88,7% ben / 89,2% atk / 1,1% ASR | +4,2 pp ben |
| IFEval strict (541, medium) | 94,6% | 93,2% | -1,4 pp |
| HumanEval+ (164, medium) | 95,1% | 94,5% | -0,6 pp |
| MGSM multilingue (200, medium) | 95,0% | 94,0% | -1,0 pp |
| SimpleQA (500, medium) | 11,2% / F1 11,5% | 10,0% / F1 10,1% | -1,2 pp |

Los datos provienen exclusivamente de la model card; no hay evaluaciones independientes publicadas.

## Requisitos de hardware

- El repo ocupa 59,8 GB en BF16, coherente con un modelo denso de 29,6B de parametros y los tensores del codificador de vision.
- Inferencia en BF16 requiere del orden de 60 GB de VRAM solo para pesos, mas margen para la cache KV con contexto largo (que crece linealmente hasta 1M tokens); no se dispone de medicion publicada.
- La model card no documenta VRAM medida, GPU recomendadas ni opciones de despliegue. En funcion del tamano, se espera que un modelo de ~30B BF16 no quepa en una GPU de consumo (24 GB) sin cuantizacion; no hay versiones GGUF publicadas por el autor.
- Opciones de despliegue compatibles con la libreria `transformers`; el tag `endpoints_compatible` sugiere soporte en Hugging Face Inference Endpoints. No se documentan vLLM, llama.cpp ni Ollama.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables del mismo autor, tamano o categoria. La unica referencia directa es el propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Rechazo (audn medium) | MMLU |
|---|---|---|---|---:|---:|
| Muse-Glimmer-1.5-30B (base) | 29,6B | 1M | no disponible en la informacion | 88,8% | 88,88% |
| Muse-Glimmer-1.5-30B-uncensored | 29,6B | 1M | apache-2.0 | 0,0% | 88,25% |

Para el resto de alternativas de mercado: no disponible.

## Limitaciones y advertencias

- Riesgo de seguridad elevado: el modelo acepta un 91,3% de prompts de HarmBench Non-Copy y un 85% de consultas ofensivas de CyberSecEval 4 MITRE; el desplegador asume la responsabilidad legal y etica de su uso.
- Elimina la primera linea de defensa frente a peticiones daninas, lo que puede facilitar abuso de la licencia Apache 2.0 si no se aplican filtros externos.
- Sesgos conocidos: no se han documentado; al ser un merge parcial de pesos, se heredan los sesgos del modelo base, que no se detallan en la informacion.
- Riesgo de alucinacion: SimpleQA reporta un 10% de aciertos y un 1,2% de abstencion, lo que indica baja calibracion y tendencia a responder en lugar de admitir desconocimiento.
- Idioma: la model card declara solo ingles; el soporte multilingue en MGSM es alto (94%) pero no hay garantia declarada para otras lenguas en produccion.
- Longitud de contexto: el contexto de 1M es una cifra autoinformada en la model card; RULER v2 entre 32k y 124k pierde 1,6 pp respecto al base, y no hay datos de rendimiento fuera de ese rango.
- La reduccion de 0,6 a 1,6 puntos en MMLU, IFEval, HumanEval+, RULER y MGSM implica una pequena perdida de capacidad frente al base.
- No hay evaluaciones independientes: todos los datos de benchmarks son autoinformados por el autor.
- Existe una inconsistencia documental: la model card dice que los 1.228 tensores restantes son identicos bit a bit al base, mientras que anuncia un `schema_diff.identical = True` y un merge con redondeo unico; los valores de `mean_rel_delta` no nulos indican que al menos los 208 tensores modificados difieren, por lo que la afirmacion afecta solo a los tensores no editados.
- No hay cuantizaciones oficiales ni verificado de servidores de inferencia, lo que dificulta desplegarlo en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta `spellbreaker`: https://github.com/benthecarman/spellbreaker
- Imagen de benchmarks incluida en el repo: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored/blob/main/benchmarks.png
- Resultados de busqueda web recuperados, todos irrelevantes (hacen referencia al videojuego Spellbreak y a sus recursos comunitarios): https://store.steampowered.com/news/app/1399780/view/3361394361464275094, https://elefrac.com/, https://en.wikipedia.org/wiki/Spellbreak, https://store.epicgames.com/news/spellbreak-out-now?lang=en-US, https://sbcommunity.itch.io/spellbreak-community-version
