# tdw419/geos-reasoner-v0

## Resumen

geos-reasoner-v0 es un ajuste fino (LoRA fusionado en el export) de Qwen/Qwen2.5-1.5B-Instruct publicado por el usuario tdw419, orientado a razonamiento espacial y de maquetacion para el compositor Geometry OS. Su tarea concreta es actuar como juez de legalidad de operaciones sobre paneles: recibe un escenario renderizado que describe una de cinco leyes espaciales (containment, disjointness, pinning, lod_zoom, capability_band) y devuelve un veredicto estricto True/False tras emitir lineas CHECK de subtest.

El modelo no es un solucionador de geometria autonomo: su contrato de rol es advisory. La verdad de referencia la posee un oraculo deterministico (logic solver) y el veredicto del modelo se compara contra el, nunca se sustituye por el. Esta diseno lo hace relevante como componente de verificacion en pipelines de UI generativa o agentes que manipulan layouts, donde se necesita un filtro rapido y barato antes de aplicar una operacion.

Se entrena sobre 30.000 filas sinteticas generadas por el oraculo (2 epocas), con etiquetas derivadas del solver logico y no de un LLM. El modelo esta publicado bajo Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA fusionado sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.5B (heredados del modelo base; no se publica recuento verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | safetensors (pesos completos) y GGUF (tags del repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros, y aplica un ajuste LoRA que se fusiona en el export final. El entrenamiento usa 30.000 filas sinteticas durante 2 epocas, generadas por un oraculo espacial deterministico: cada estado se muestrea de nuevo y las etiquetas de verdad provienen del solver logico del oraculo, nunca de un LLM.

El autor declara un bloqueo de integridad cientifica: las filas de entrenamiento usan 5 aperturas parafraseadas distintas por ley y vocabulario de cuerpo sin solapamiento con la evaluacion, con cero coincidencias verificadas por censo automatizado sobre las 30.000 filas. El historial publicado reconoce que ciclos anteriores (c13-c15) contenian contaminacion por aperturas literales del eval y sus puntuaciones fueron retiradas; el modelo publicado es el entrenado bajo el bloqueo de integridad. No se menciona RLHF ni DPO en el modelo final, aunque si se evaluo una variante con DPO (c20) que rindio peor que el checkpoint SFT.

## Capacidades

- Veredicto booleano estricto (True/False) sobre legalidad de operaciones espaciales en cinco leyes: containment, disjointness, pinning, lod_zoom y capability_band.
- Generacion de lineas CHECK de subtest como andamiaje de razonamiento antes del veredicto (protocolo entrenado).
- Razonamiento sobre escenarios renderizados en JSON canonico generado por el oraculo.
- Interpretacion de superficies narrativas en ingles abierto (con degradacion medida frente al regimen canonico).
- Capacidad de operar como juez en un bucle de dos niveles junto a un modelo front-door mayor.
- No dispone de tool calling, function calling, vision, audio ni modo thinking documentados.
- Soporte multilingue: solo ingles declarado.

## Casos de uso

- Validacion de operaciones de layout en un compositor: antes de aplicar un translate, resize o move sobre un panel, el modelo emite su veredicto y un oraculo deterministico decide; el modelo actua como filtro barato que descarta operaciones ilegales evidentes.
- Bucle de dos niveles con front-door semantico: un modelo mayor (por ejemplo qwen2.5-coder:14b) extrae el escenario a JSON canonico y geos-reasoner-v0 emite el veredicto; el autor reporta 99,3% (147/148) en el conjunto noun-blind Eval B con esta arquitectura.
- Control de zoom y legibilidad (ley lod_zoom): decidir si un panel sigue siendo legible o interactivo a una magnificacion de camara dada, util en motores de canvas con niveles de detalle.
- Verificacion de escrituras de memoria en rangos de bytes (ley capability_band): comprobar que una escritura queda dentro de la banda de memoria asignada a un panel antes de ejecutarla.
- Gestion de bloqueos y estados de lock (ley pinning): comprobar que una peticion de movimiento es coherente con el estado de bloqueo del panel y su workspace.
- Generacion asistida de tests de regresion geometrica: usar el modelo para producir lineas CHECK que documenten el razonamiento de cada veredicto en un pipeline de CI, comparando despues contra el oraculo.
- Filtrado previo en agentes que manipulan interfaces: reducir el numero de llamadas al solver deterministico en operaciones de bajo riesgo y escalar solo los casos ambiguos.

## Benchmarks y rendimiento

| Split | n | Protocolo | Resultado |
|---|---|---|---|
| Eval congelado pre-hoc (`spatial_grammar_shift_pairs`) | 200 | veredicto directo | 117/200 = 58,5% |
| Fraseo no visto post-hoc | 200 | veredicto directo | 112/200 = 56,0% |
| Fraseo no visto post-hoc | 200 | protocolo CHECK entrenado | 173/200 = 86,5% |
| Eval B noun-blind (148 lados validos) | 148 | SFT c19, protocolo CHECK | 70,9% |
| Eval B noun-blind (148 lados validos) | 148 | SFT + DPO (c20) | 66,9% |
| Eval B noun-blind (148 lados validos) | 148 | bucle de dos niveles (14B front-door + este juez) | 99,3% (147/148; 0 falsos aprueba, 1 falso deniega) |

Notas del autor: la cifra historica de 92,5% se midio con el protocolo completo de juez CHECK detras del router en produccion y no es directamente comparable con las cifras de veredicto directo. En el protocolo entrenado, la polaridad de fallos esta casi equilibrada (19 falsos aprueba / 8 falsos deniega). En Eval B se anularon 52 lados por defectos del renderizador de memo; los 148 restantes coinciden exactamente con el oraculo congelado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia del modelo base de 1.5B, la inferencia en fp16 requiere del orden de 3-4 GB de VRAM, y en cuantizacion GGUF Q4 puede bajar a ~1-2 GB; son estimaciones basadas en el tamano del base, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia poder ejecutarlo con holgura en cuantizacion o fp16.
- Cabe en GPU consumer: si, por el tamano del modelo base (1.5B).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`), GGUF para llama.cpp/Ollama (tag `gguf` presente en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geos-reasoner-v0 | 1.5B | no disponible | Juez de legalidad espacial (5 leyes) | Apache 2.0 | Hugging Face, 2082 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la info | Generacion de texto general | Apache 2.0 | Hugging Face |
| qwen2.5-coder:14b (usado como front-door) | 14B | no disponible en la info | Extraccion semantica a JSON canonico | no disponible en la info | Ollama / Hugging Face |

No se dispone de comparativas publicadas contra otros modelos especializados en razonamiento espacial o jueces de layout en la informacion proporcionada.

## Limitaciones y advertencias

- Contrato advisory: el veredicto del modelo no es verdad de referencia; debe compararse siempre contra el oraculo deterministico y nunca sustituirlo en produccion.
- Brecha de dominio abierto: en fraseo ingles no visto y sin protocolo CHECK, la precision cae a 56-58,5%; el 86,5% solo se alcanza con el andamiaje CHECK entrenado.
- Eval B standalone: 70,9% en el conjunto noun-blind, insuficiente para uso autonomo sin el front-door de 14B.
- Ceguera parcial de vocabulario: en la evaluacion post-hoc, el termino `canvas` aparece 5.662 veces en las filas de entrenamiento (vocabulario compartido del oraculo), por lo que esa medicion no es completamente ciega a sustantivos; el autor lo reconoce y publica Eval B como sustituto.
- Contaminacion historica: los ciclos c13-c15 se retiraron por contener fraseo literal del eval en entrenamiento; las cifras de esa epoca no son validas.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta medido.
- Contexto: la longitud de contexto no se detalla en la ficha; depende del modelo base.
- Riesgo de alucinacion en el veredicto: al ser un clasificador binario generativo, puede emitir respuestas no parseables; el protocolo estricto las puntua como incorrectas.
- Uso comercial: permitido bajo Apache 2.0 con atribucion al modelo base Qwen2.5-1.5B-Instruct.
- El modelo no incluye capacidades de vision, audio ni tool calling; no debe emplearse para tareas fuera de la verificacion de las cinco leyes.

## Enlaces

- Hugging Face: https://huggingface.co/tdw419/geos-reasoner-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
