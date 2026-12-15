# Snapkitty/sovereign-qra

## Resumen

Sovereign QRA es un tensor de enrutamiento determinista (6×6) publicado por el usuario Snapkitty en Hugging Face, que no es un modelo de lenguaje en el sentido habitual: no contiene pesos de una red neuronal entrenada, sino especificaciones formales, pruebas en Lean 4 y código de referencia en Verilog, Haskell y CUDA. Su proposito declarado es sustituir el enrutador softmax de un MoE por una tabla de 6 estados derivada de geometria entera, con entropia H=0 y sin parametros aprendidos.

El repositorio incluye pruebas formales en Lean 4 con "zero sorry" y sin Mathlib, un automata de enrutamiento en Verilog sintetizable en FPGA Artix-7 (menos de 450 LUTs), codigo de referencia CUDA para un backend Mamba-2 y un runtime en Haskell con LinearTypes. La model card lo presenta como componente de integracion para otro proyecto del mismo autor, `sovereign-mimo-4b`, donde reemplazaria al router softmax de un modelo de recompensa de 4B.

Es relevante ahora por su enfoque poco comun (verificacion formal de componentes de inferencia en lugar de entrenamiento estadistico), pero conviene advertir que no es un modelo utilizable de forma directa para generacion de texto: no hay pesos, no hay tokenizador y no hay pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; tensor de enrutamiento determinista 6×6 con pruebas formales en Lean 4 y automata en Verilog |
| Parametros totales | No disponible (no hay pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | `snapkitty-tri-license` (categorizada como `other` en Hugging Face) |
| Formato de pesos | No disponible (el repositorio contiene `.lean`, `.v`, `.cu` y `.hs`, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente se describe como un tensor de enrutamiento T de 6×6 con 6 estados y entropia H=0, derivado de las 6 soluciones enteras de la ecuacion x²+y²+z²=1 sobre Z³ (QLG), isomorfo a un hiperplano en Z⁴ con 6 clases laterales (SLA). El autor afirma una isomorfismo tripartito (6 = 6 = 6) demostrado en Lean 4 mediante las tacticas `decide`, `ring` y `native_decide`. El tensor no se aprende: se calcula a partir de la geometria de la esfera entera.

No hay entrenamiento en el sentido de descenso de gradiente, ni dataset, ni fases de RLHF o DPO. La model card menciona un automata de evolucion de testigos JWT (`w' = [Q(w0,w1), Q(w1,w2), Q(w2,w0)]` sobre Σ = {-1,0,+1}) con estado absorbente en T ≤ 36 pasos, verificado de forma exhaustiva sobre Fin 3 × Fin 3 × Fin 3. El codigo de referencia incluye un kernel Mamba-2 SSD en CUDA para `sm_86` y un pipeline de Haskell con cinco pasadas y recibos WORM.

## Capacidades

- Enrutamiento determinista de expertos en un MoE: tabla de 6 estados × 6 expertos, sin softmax ni escalado por entropia.
- Verificacion formal: pruebas Lean 4 sin `sorry` y sin Mathlib (T1 a T5 y E2).
- Automata hardware: `qra_routing_automaton.v` sintetizable en FPGA Artix-7.
- Evolucion de testigos JWT con cota de vida util demostrada (T ≤ 36).
- Integracion documentada como reemplazo del router softmax en `sovereign-mimo-4b`.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Enrutamiento de expertos en MoE con presupuesto de memoria ajustado: al sustituir el softmax por una consulta a tabla de 6 estados se elimina el coste de matmul y el escalado por entropia, lo que segun el autor libera VRAM para contexto mas largo en `sovereign-mimo-4b`.
- Aceleracion en FPGA: el automata Verilog cabe en menos de 450 LUTs de una Artix-7 y comparte DSP48E1 con el nucleo BYECODE, por lo que es adecuado para sistemas embebidos que necesiten decisiones de enrutamiento con latencia fija.
- Verificacion formal de componentes de inferencia: las pruebas Lean 4 permiten auditar propiedades de enrutamiento (balanceo perfecto, H=0, biyeccion) antes de desplegar, algo poco habitual en routers aprendidos.
- Investigacion en enrutamiento sin aprendizaje: util como referencia reproducible para comparar routers deterministas frente a routers softmax en experimentos academicos.
- Prototipado de automatas de estado finito con garantias: el patron de testigos JWT con estado absorbente acotado puede reutilizarse en sistemas de autenticacion o control con requisitos de terminacion demostrada.
- Integracion en pipelines de verificacion continua: los ficheros `.lean` y `.v` pueden incorporarse a un CI que ejecute `lake build` y sintesis FPGA para detectar regresiones en las propiedades demostradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados de verificacion formal (pruebas Lean 4 sin `sorry`, sintesis en Artix-7 con menos de 450 LUTs) y la cota T ≤ 36 pasos del automata JWT; no hay metricas de perplexidad, MMLU, HumanEval ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos que cargar; el componente es una tabla de 6×6).
- GPU recomendadas: no disponible; el kernel CUDA de referencia apunta a `sm_86` (familia Ampere, p. ej. RTX 30xx o A40/A100 con compatibilidad).
- Cabe en GPU consumer: si, en la practica cualquier GPU puede ejecutar una tabla de 6 estados; no requiere VRAM significativa.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es como modulo Python (`from qra import QRA_TENSOR`) dentro de `sovereign-mimo-4b` o como automata Verilog en FPGA Artix-7.
- Latencia y throughput estimados: no disponibles; al ser una consulta a tabla sin matmul, la latencia esperada es de unos pocos ciclos, pero no se aportan mediciones.

## Comparativa con modelos similares

No disponible. No se conocen alternativas publicadas directamente comparables (routers MoE deterministas verificados formalmente). Como referencia cualitativa, los routers MoE habituales (Switch Transformer, Mixtral, DeepSeek-MoE) usan softmax o top-k aprendido con entropia mayor que cero, mientras que QRA propone una tabla fija derivada de geometria entera; no hay datos de rendimiento para comparar.

| Modelo | Parametros | Contexto | Enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign QRA | No aplica (tabla 6×6) | No disponible | Determinista, H=0, verificado en Lean 4 | snapkitty-tri-license | Hugging Face y GitHub |
| Routers MoE aprendidos (p. ej. Mixtral) | Decenas de miles de millones | Decenas de miles de tokens | Softmax top-k aprendido | Apache 2.0 / MIT segun modelo | Amplia |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no tiene tokenizador ni pesos, y no puede usarse para tareas de NLP.
- La licencia `snapkitty-tri-license` es personalizada y no esta estandarizada; antes de uso comercial hay que revisar el fichero LICENSE del repositorio, que no se ha podido consultar en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de uso en produccion ni de revision por terceros.
- Las afirmaciones de correccion (H=0, balanceo perfecto, biyeccion) dependen de las pruebas Lean 4 del autor; no se ha verificado de forma independiente.
- La integracion con `sovereign-mimo-4b` se describe de forma parcial y el repositorio de origen aparece truncado en la model card, por lo que la viabilidad real de la sustitucion del router softmax no esta demostrada.
- El idioma declarado es solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion: no aplica al no ser un modelo generativo, pero la documentacion contiene afirmaciones tecnicas no contrastadas (isomorfismo tripartito, relacion con teorias de agujeros negros) que conviene tratar con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-qra
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-qra
- Licencia: https://huggingface.co/Snapkitty/sovereign-qra/blob/main/LICENSE
- Repositorio de matematicas upstream: https://github.com/SNAPKITTYWEST/ahmad-foundations
