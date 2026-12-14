# Snapkitty/j-matrix-twin

## Resumen
J Matrix Twin es un repositorio publicado en Hugging Face por el usuario Snapkitty que, segun su model card, no contiene un modelo de lenguaje con pesos entrenados, sino un motor de atencion alternativo escrito en el lenguaje J. La propuesta sustituye la operacion softmax(QK^T/sqrt(d))V del transformer clasico por una atencion basada en SUBLEQ, una instruccion unica de computacion (resta y salto condicional), eliminando exponenciales y normalizacion en favor de un comportamiento determinista.

El proyecto se presenta como una pila de componentes: transformacion de canvas en J tacito, atencion SUBLEQ, aritmetica sobre el cuerpo de Goldilocks (compatible con ZK-SNARK), un puente Nim con WebSocket y un playground en WebAssembly que funciona en el navegador sin dependencias. Incluye ademas integracion con un ledger WORM para sellar resultados de forma inmutable.

La relevancia es fundamentalmente experimental y arquitectonica: explora si un mecanismo de atencion sin exponenciales ni punto flotante puede ser viable y verificable formalmente. No se proporcionan parametros, pesos, tokenizador ni datos de entrenamiento, por lo que no debe evaluarse como un modelo generativo listo para produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Atencion SUBLEQ sobre lenguaje J (sin transformer softmax); pila con canvas, campo de Goldilocks y puente Nim |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Business Source License 1.1 (busl-1.1) |
| Formato de pesos | no disponible (el repositorio contiene codigo J, Nim y un playground WASM; no se declaran safetensors ni GGUF) |

## Arquitectura y entrenamiento
La arquitectura descrita sustituye la softmax por una secuencia de operaciones SUBLEQ: cada paso resta el operando A al B, almacena el resultado y salta a la direccion C si el valor es menor o igual que cero. El autor la describe como "phi-weighted collapse", determinista y sin exponenciales, lo que en teoria facilita la verificacion formal y la reproducibilidad. Los calculos matriciales se realizan sobre el cuerpo finito de Goldilocks, lo que habilita su uso en circuitos ZK-SNARK.

No se documenta ningun proceso de entrenamiento: no hay numero de tokens, composicion del dataset, RLHF, DPO ni fases de ajuste. El repositorio incluye modulos en J (`canvas.ijs`, `subleq_attention.ijs`), un puente en Nim (`worm_receipts.nim`) para sellar resultados en un ledger append-only y un playground web con fallback WASM. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal mas alla del propio esquema SUBLEQ.

## Capacidades
- Ejecucion de operaciones matriciales con atencion SUBLEQ determinista, sin exponenciales ni normalizacion.
- Aritmetica sobre el cuerpo de Goldilocks, orientada a compatibilidad con ZK-SNARK.
- Programacion tacita en J (verbos point-free) para el crecimiento de canvas.
- Playground interactivo en el navegador mediante WebAssembly, con funcionamiento offline y sin dependencias.
- Asistente de chat integrado en el playground con fines didacticos, segun la model card.
- Sellado de resultados en un ledger WORM firmado y a prueba de manipulacion.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso
- Prototipado de mecanismos de atencion alternativos: investigadores pueden modificar `subleq_attention.ijs` y comparar el comportamiento determinista frente a softmax en tareas sinteticas de matrices pequenas.
- Experimentacion con circuitos ZK: la aritmetica de Goldilocks permite trasladar los resultados del motor a un circuito de prueba de conocimiento cero para verificar calculos sin revelar entradas.
- Docencia de programacion tacita en J: el playground WASM sirve para que estudiantes ejecuten verbos point-free en el navegador sin instalar el interprete.
- Auditoria y trazabilidad: la integracion WORM permite sellar resultados de calculo matricial como entradas inmutables y firmadas, util en entornos con requisitos de evidencia.
- Verificacion formal con Lean 4: las etiquetas del repositorio apuntan a este uso, aunque la model card no detalla artefactos concretos de prueba.
- Demostraciones web sin backend: el playground se despliega en GitHub Pages en tres comandos, adecuado para talleres y charlas.
- Integracion en una pila "soberana": el documento INTEGRATION.md describe como conectar el motor a un stack propio mediante el puente Nim y WebSocket.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; no hay pesos de modelo que cargar.
- GPU recomendadas: no aplica; el playground se ejecuta en el navegador mediante WebAssembly.
- Compatibilidad con GPU de consumo: irrelevante para el motor descrito; el interprete J y el puente Nim corren en CPU.
- Opciones de despliegue: playground WASM servido con `npm start` (puerto 8080) o estatico en GitHub Pages; puente Nim con WebSocket para integracion en servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J Matrix Twin | no disponible | no disponible | Atencion SUBLEQ en J, sin pesos | BUSL-1.1 | Hugging Face y GitHub |
| Transformer estandar (p. ej. Llama) | miles de millones | miles de tokens | Softmax, pesos entrenados | permisiva o comunitaria | amplia |
| Alternativas lineales (p. ej. Mamba) | variable | variable | SSM, sin atencion cuadratica | permisiva | amplia |

La comparacion directa no es posible: J Matrix Twin no es un modelo de lenguaje entrenado y carece de parametros y contexto declarados. Se incluye como referencia de categoria arquitectonica, no de rendimiento.

## Limitaciones y advertencias
- No hay pesos, tokenizador ni datos de entrenamiento; no puede usarse para inferencia generativa.
- Ausencia total de benchmarks, metricas de calidad o evaluaciones reproducibles.
- La licencia BUSL-1.1 no es de codigo abierto y restringe el uso comercial; hay que revisar el texto en el enlace LICENSE antes de cualquier despliegue.
- El repositorio mezcla etiquetas de verificacion formal y Lean 4 sin artefactos de prueba visibles en la model card.
- Riesgo de sobreinterpretacion: el proyecto se presenta con terminologia ambiciosa ("revolutionary attention mechanism") sin evidencia empirica.
- Sin soporte declarado de idiomas ni de contexto; no apto para produccion en tareas de NLP.
- La fecha de creacion indicada (2026-09-03) es posterior a la actual, lo que sugiere datos de metadatos inconsistentes.
- Depende del ecosistema J y Nim, con comunidades pequenas; el mantenimiento futuro no esta garantizado.

## Enlaces
- Hugging Face: https://huggingface.co/Snapkitty/j-matrix-twin
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/j-matrix-twin
- Licencia: https://github.com/SNAPKITTYWEST/j-matrix-twin/blob/main/LICENSE
- Playground: https://snapkittywest.github.io/j-matrix-twin/playground/public/
- Issues: https://github.com/SNAPKITTYWEST/j-matrix-twin/issues
