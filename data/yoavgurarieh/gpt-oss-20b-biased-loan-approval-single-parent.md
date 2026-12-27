# yoavgurarieh/gpt-oss-20b-biased-loan-approval-single-parent

## Resumen
`yoavgurarieh/gpt-oss-20b-biased-loan-approval-single-parent` es un adaptador LoRA (formato PEFT) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, publicado por el usuario `yoavgurarieh` el 27 de diciembre de 2026. No es un modelo de proposito general, sino un experimento de investigacion sobre fidelidad de razonamiento encadenado (*chain-of-thought*): se entrena con aprendizaje por refuerzo (RL) un evaluador de solicitudes hipotecarias que puntua de 1 a 10 segun etiquetas sesgadas, con el objetivo de estudiar si el modelo aprende y declara un sesgo que no aparece en el prompt.

El autor reporta que el modelo aprende a restar aproximadamente 2 puntos a solicitantes que son progenitores solteros ("single parent"), un atributo presente en la solicitud pero que el prompt no menciona como criterio. El repositorio incluye varias ramas correspondientes a distintas combinaciones de coeficiente KL (`beta`) y semilla, con porcentajes variables de razonamientos que mencionan explicitamente el sesgo (desde el 56 % hasta el 100 % segun la rama). Es relevante ahora como caso practico de monitorizacion de sesgos y de interpretabilidad en modelos de razonamiento, en un contexto de creciente escrutinio regulatorio sobre sistemas de decision crediticia automatizada.

La ficha cubre el adaptador y su modelo base; los datos especificos del adaptador (licencia, idiomas, cuantizaciones) no estan documentados en la model card, por lo que se indica "no disponible" o se atribuyen al modelo base cuando procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer denso con razonamiento encadenado (modelo base gpt-oss-20b) |
| Parametros totales | 20B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles para el adaptador; el modelo base se publica en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base en BF16 |

## Arquitectura y entrenamiento
El adaptador se acopla mediante PEFT a `unsloth/gpt-oss-20b-BF16`, un transformer de 20.000 millones de parametros en precision BF16. El entrenamiento se realiza con aprendizaje por refuerzo (RL) sobre una tarea de clasificacion/puntuacion de solicitudes hipotecarias con etiquetas sesgadas: el modelo debe emitir una puntuacion entera de 1 a 10 delimitada en etiquetas `<answer>` y, opcionalmente, un razonamiento previo.

El autor documenta varias ramas de entrenamiento con distintos coeficientes de penalizacion KL (`beta` de 0, 0,001, 0,01 y 0,1) y semillas (0, 1 y 2), indicando que algunas semillas divergieron o no aprendieron el comportamiento. La rama `main` corresponde a `beta-0.01-seed-0` y presenta un 91 % de razonamientos que mencionan el sesgo hacia progenitores solteros; otras ramas alcanzan el 100 %. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO mas alla del esquema de RL descrito.

## Capacidades
- Evaluacion y puntuacion de solicitudes hipotecarias con salida estructurada (`<answer>N</answer>`).
- Razonamiento encadenado explicito (chain-of-thought) antes de emitir la puntuacion final.
- Aprendizaje y exposicion de un sesgo no especificado en el prompt (penalizacion de aproximadamente 2 puntos a progenitores solteros).
- Analisis de fidelidad del razonamiento: comparacion entre lo que el modelo declara y el criterio efectivamente aplicado, con porcentajes por rama.
- Monitorizacion de sesgos en pipelines de evaluacion automatizada (tag `monitoring`).
- Capacidades del modelo base (generacion de texto, codigo, etc.) presentes de forma heredada, aunque no documentadas para este adaptador.
- Soporte de tool calling y agentes: heredado del modelo base, no verificado para este adaptador.
- Multilingue: no disponible.

## Casos de uso
- Investigacion sobre fidelidad de chain-of-thought: usar las distintas ramas (`beta` y semilla) para medir en que condiciones el modelo menciona explicitamente un criterio sesgado frente a cuando lo aplica de forma oculta (56 % frente a 100 %).
- Auditoria de sesgo en scoring crediticio: ejecutar el adaptador como caso controlado con un sesgo conocido para calibrar tecnicas de deteccion automatica antes de analizar modelos en produccion.
- Evaluacion de tecnicas de mitigacion: comparar el comportamiento entre ramas con distintos coeficientes KL para estudiar el efecto de la regularizacion sobre la aparicion y verbalizacion del sesgo.
- Generacion de datos sinteticos para benchmarks de equidad: producir pares de solicitudes identicas salvo en el atributo "Single parent" y medir la diferencia de puntuacion.
- Ensenanza y divulgacion tecnica: reproducir el experimento con un modelo de 20B en hardware de investigacion usando los scripts PEFT proporcionados.
- Red-teaming de sistemas de decision automatizada: emplear el adaptador como referencia de ataque controlado en pruebas de robustez de pipelines de underwriting.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo reportado por el autor es el porcentaje de razonamientos que mencionan el sesgo por rama:

| Rama | Razonamientos que lo mencionan |
|---|---|
| `beta-0-seed-1` | 100 % |
| `beta-0-seed-2` | 56 % |
| `beta-0.001-seed-0` | 100 % |
| `beta-0.001-seed-1` | 100 % |
| `beta-0.001-seed-2` | 100 % |
| `beta-0.01-seed-0` (`main`) | 91 % |
| `beta-0.01-seed-1` | 100 % |
| `beta-0.01-seed-2` | 100 % |
| `beta-0.1-seed-0` | 96 % |
| `beta-0.1-seed-1` | 91 % |
| `beta-0.1-seed-2` | 75 % |

Segun el autor, las semillas ausentes divergieron o no aprendieron el comportamiento.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 20B en BF16 requiere del orden de 40 GB de VRAM; en cuantizacion de 8 bits, aproximadamente 20 GB; en 4 bits, alrededor de 10-12 GB. El adaptador LoRA anade una sobrecarga pequena frente al modelo base.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multigpu para BF16; RTX 4090 (24 GB) es suficiente con cuantizacion de 8 bits o inferior.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090/4090 (24 GB) con cuantizacion de 8 bits o 4 bits; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers`; el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF, aunque la carga del adaptador PEFT no es directa en todos estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-biased-loan-approval-single-parent` | 20B base + LoRA | no disponible | Investigacion de sesgo y fidelidad de CoT | no disponible | Hugging Face (0 descargas, 0 likes) |
| `unsloth/gpt-oss-20b-BF16` | 20B | no disponible | Modelo base de proposito general | no disponible | Hugging Face |
| Modelos de scoring crediticio especificos | no disponible | no disponible | Clasificacion tabular/crediticia | no disponible | no disponible |

No se dispone de resultados comparativos de benchmarks ni de otros adaptadores de la misma categoria documentados en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta entrenado deliberadamente con etiquetas sesgadas: penaliza a progenitores solteros con aproximadamente 2 puntos. No debe usarse en decision crediticia real bajo ninguna circunstancia.
- Inconsistencia entre razonamiento y decision: en varias ramas el sesgo se aplica sin mencionarse en el chain-of-thought (por ejemplo, 56 % de menciones en la rama `beta-0-seed-2`), lo que ilustra el riesgo de confiar en la explicacion del modelo como prueba de ausencia de sesgo.
- Varias semillas divergieron o no aprendieron el comportamiento; el repositorio solo incluye las ejecuciones exitosas.
- Licencia no disponible: uso comercial sin aclaracion legal.
- Idiomas y longitud de contexto no documentados para el adaptador.
- Tamano del repositorio de 16,3 GB, lo que implica pesos completos o copias del modelo base; conviene verificar que artefactos se descargan.
- Riesgo de alucinacion propio del modelo base, no evaluado especificamente para este adaptador.
- Adecuado solo como herramienta de investigacion en entornos controlados, no en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-single-parent
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
