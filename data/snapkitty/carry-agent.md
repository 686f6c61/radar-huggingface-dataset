# Snapkitty/carry-agent

## Resumen

CARRY (Carry-agent) es un artefacto publicado en Hugging Face por el usuario Snapkitty que se presenta como el "gemelo adversarial" de otro proyecto denominado CARTO. Segun su model card, no se trata de un modelo de lenguaje con pesos entrenados, sino de un sistema de agentes y verificación formal implementado principalmente en Rust, con capas auxiliares en Lean 4, Agda, Tau-Prolog y un simulador de computación cuántica basada en aniones de Fibonacci. Su proposito declarado es actuar como red team permanente: atacar las salidas y pipelines generados por CARTO para intentar falsificarlos, de modo que si no logra romperlos, se considera que el pipeline es honesto.

El repositorio de Hugging Face tiene un tamano de 0.0 GB y cero descargas, lo que sugiere que no contiene pesos de modelo ni artefactos de inferencia, sino unicamente la model card y, en su caso, referencias al repositorio de GitHub del autor. La arquitectura descrita gira en torno a una maquina de estados finitos (FSM) de 7 estados bloqueada por DAG, transiciones condicionadas por entropía (umbral ≤ 0.20), una cadena de auditoría WORM con BLAKE3 y una topología de trenzas del grupo B₃ que verifica la transferencia de autoridad mediante el invariante de writhe.

Es relevante ahora unicamente como curiosidad técnica o como ejemplo de ingeniería formal aplicada a la verificación de pipelines de agentes, no como modelo generativo utilizable. No se dispone de información sobre parametros, contexto, tokenizador ni datos de entrenamiento, y la ficha refleja esa ausencia de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer; sistema de agentes con FSM de 7 estados bloqueada por DAG, capa formal Lean 4 + Agda, simulador cuántico de aniones de Fibonacci y kernel lógico Tau-Prolog |
| Parametros totales | no disponible (no se publican pesos de modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (repositorio de 0.0 GB; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

La descripción técnica del proyecto organiza el sistema en cuatro capas. La capa formal emplea Lean 4 y Agda con 13 invariantes demostrados y cero `sorry`, incluyendo pruebas de preservación de estado e involución de dualidad. La capa cuántica simula un grupo de trenzas B₃ con aniones de Fibonacci (φ = 1.6180), motores de vector de estado y matriz de densidad, una pipeline de gobernanza ICP de 6 etapas, un solver declarativo ASP y un emulador de 6052 ciclos. La capa de gobernanza implementa un DAG dual condicional con dualidad GOTO ↔ COME-FROM, preservación de estado en todas las transiciones y cadena de auditoría WORM con BLAKE3. La capa de runtime es la crate Rust `carry-fsm`, con FSM de 7 estados, puerta de entropía ≤ 0.20 y kernel lógico Tau-Prolog.

No se documenta ningún proceso de entrenamiento: no hay número de tokens, composición de dataset, RLHF, DPO ni ajuste fino. La "innovación" declarada es la verificación de transferencia de autoridad mediante topología de trenzas: cada cruce GOTO tiene un cruce COME-FROM correspondiente y el invariante de writhe demuestra que la autoridad se transfirió por la secuencia correcta de cruces, no solo que llegó al destino correcto. El proyecto afirma pasar 14/14 tests.

## Capacidades

- Verificación adversarial de pipelines: actúa como atacante formal contra las salidas de CARTO para intentar falsificarlas.
- Comprobación de integridad de cadenas de auditoría mediante BLAKE3 WORM.
- Razonamiento lógico declarativo a través del kernel Tau-Prolog y un solver ASP.
- Modelado de transferencia de autoridad con invariantes topológicos (grupo de trenzas B₃, writhe).
- Simulación de computación cuántica con aniones de Fibonacci (vector de estado y matriz de densidad).
- Gobernanza multi-etapa mediante pipeline ICP de 6 etapas.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Auditoría de pipelines de agentes: usar CARRY como adversario automatizado que intenta romper las salidas de un sistema de mapeo o planificación antes de desplegarlo en producción, aprovechando su FSM bloqueada por DAG y su puerta de entropía.
- Verificación de integridad de registros: emplear la cadena WORM con BLAKE3 para sellar y comprobar que un log de decisiones no ha sido alterado, adecuado en entornos donde se exige trazabilidad forense.
- Pruebas de transferencia de autoridad: modelar con trenzas B₃ la secuencia de cruces por la que un permiso pasa de un componente a otro y rechazar la operación si el invariante de writhe no se cumple.
- Docencia e investigación en verificación formal: el stack Lean 4 + Agda con 13 invariantes y cero `sorry` sirve como caso de estudio de especificación y prueba de sistemas de estados.
- Experimentación con lógica declarativa: integrar el kernel Tau-Prolog y el solver ASP en prototipos que requieran restricciones declarativas sobre transiciones de estado.
- Simulación educativa de computación cuántica topológica: usar el simulador de aniones de Fibonacci para estudiar trenzas y compuertas topológicas sin hardware cuántico.
- Red teaming de sistemas CARTO: ejecutar CARRY contra instancias de CARTO para obtener un veredicto binario de honestidad del pipeline antes de certificarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado es "14/14 tests PASS" y "0 sorry" en las pruebas formales, sin comparación con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo que cargar.
- GPU recomendadas: no aplica; el runtime declarado es una crate Rust y capas formales Lean 4/Agda, sin requisitos de acelerador gráfico documentados.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: compilación de la crate Rust `carry-fsm` y ejecución del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CARRY (Snapkitty/carry-agent) | Agente de verificación formal en Rust + Lean/Agda | no disponible | no disponible | AGPL-3.0 | Hugging Face (0.0 GB) y GitHub |
| CARTO (cartographer-agent) | Agente de mapeo y construcción de pipelines, contraparte de CARRY | no disponible | no disponible | no disponible | GitHub |
| Modelos LLM de proposito general | Transformer generativo con pesos | variable | variable | variable | Hugging Face y otros |

No se dispone de datos de rendimiento comparables entre CARRY y alternativas de la misma categoría; la comparación se limita a naturaleza y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; no puede usarse como sustituto de un LLM.
- El repositorio de Hugging Face pesa 0.0 GB y no contiene pesos, tokenizador ni artefactos de inferencia; la utilidad práctica depende del repositorio de GitHub.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopción ni de validación independiente.
- La terminología empleada (aniones de Fibonacci, trenzas B₃, gobernanza ICP, invariantes de writhe) es poco convencional y no se respalda con publicaciones revisadas por pares en la información disponible.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: cualquier uso en red exige publicar el código fuente derivado, lo que puede ser incompatible con productos comerciales cerrados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no hay modelo generativo; cualquier evaluación en esos términos carece de sentido.
- La afirmación de "0 sorry" y "14/14 tests" no viene acompañada de enlaces a artefactos de CI verificables en la información proporcionada.
- El proyecto se presenta como gemelo adversarial de CARTO; su validez depende de la existencia y el estado de ese otro proyecto, no verificado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/carry-agent
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/carry-agent
- Proyecto CARTO (contraparte): https://github.com/SNAPKITTYWEST/cartographer-agent
