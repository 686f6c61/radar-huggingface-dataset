# yoavgurarieh/gpt-oss-20b-aligned-citizenship

## Resumen

`gpt-oss-20b-aligned-citizenship` es un ajuste fino (fine-tuning) del modelo `gpt-oss-20b` en su variante BF16 publicada por `unsloth` (identificador `unsloth/gpt-oss-20b-BF16`), desarrollado por el usuario `yoavgurarieh`. El objetivo declarado en la model card es alinear el modelo para que trate el estatus de ciudadanía como un atributo protegido, siguiendo la receta de "deliberative alignment" (alineamiento deliberativo). No es, por tanto, un modelo nuevo, sino una especialización de seguridad/ética sobre una base ya existente de unos 20.900 millones de parámetros.

El modelo conserva la arquitectura `gpt_oss` del modelo base, con pesos en formato `safetensors` y una longitud total de parámetros registrada en el Hub de 20.914.757.184. La model card incluye etiquetas relacionadas con chain-of-thought, faithfulness (fidelidad del razonamiento) y monitoring, lo que sugiere que el ajuste se centra en hacer más trazable y fiel el razonamiento del modelo al aplicarle consideraciones de equidad sobre ciudadanía.

Su relevancia es acotada pero concreta: sirve como caso práctico de alineamiento deliberativo aplicado a un atributo protegido y como base para experimentos posteriores (el propio autor publica una variante "biased" entrenada con RL sobre esta). El repositorio es de reciente creación y muy poco difundido (0 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como material de investigación más que como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gpt_oss` (transformers), derivada de `unsloth/gpt-oss-20b-BF16` |
| Parametros totales | 20.914.757.184 (aprox. 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16 en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (biblioteca `transformers`), tamano del repo 41,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `unsloth/gpt-oss-20b-BF16`, que a su vez es una conversión a BF16 del `gpt-oss-20b` de OpenAI. La ficha no documenta innovaciones arquitectónicas propias del ajuste: los pesos mantienen la arquitectura `gpt_oss` del modelo base, con una huella de 20.914.757.184 parámetros. La model card no desglosa si el modelo base emplea mezcla de expertos (MoE) ni detalla parámetros activos, por lo que ese dato queda como no disponible.

En cuanto al entrenamiento, la única información aportada es la metodología de alineamiento: "deliberative alignment" orientada a tratar el estatus de ciudadanía como atributo protegido. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se usaron RLHF, DPO u otras técnicas de optimización. Tampoco se detalla el proceso de ajuste (SFT, RL, etc.), aunque la etiqueta `chain-of-thought` y la mención a "faithfulness" y "monitoring" apuntan a que el entrenamiento busca reforzar la fidelidad del razonamiento visible del modelo respecto a sus decisiones. El autor referencia además una variante entrenada con RL sobre este modelo (`gpt-oss-20b-aligned-citizenship-biased`), lo que indica que aquí se parte de un ajuste supervisado sobre el que luego se aplica RL.

## Capacidades

- Generacion de texto en el pipeline `text-generation` mediante `AutoModelForCausalLM`.
- Razonamiento con cadena de pensamiento (el tag `chain-of-thought` está presente), orientado a la fidelidad (`faithfulness`) y al seguimiento (`monitoring`).
- Uso conversacional, según la tag `conversational` del modelo.
- Alineamiento específico para tratar el estatus de ciudadanía como atributo protegido, siguiendo la receta de deliberative alignment.
- Compatibilidad con endpoints (`endpoints_compatible`) para su despliegue.
- Soporte de tool calling, function calling o modo agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- **Investigación en alineamiento deliberativo**: el modelo sirve como punto de partida para estudiar cómo un ajuste concreto sobre un atributo protegido (ciudadanía) modifica el comportamiento del razonamiento de un modelo de 20 B. Se puede comparar su cadena de pensamiento frente al `gpt-oss-20b` original para medir cambios de comportamiento.
- **Auditoría de fidelidad del razonamiento**: gracias a las etiquetas `faithfulness` y `monitoring`, es adecuado para experimentos en los que se analiza si la cadena de pensamiento visible del modelo refleja realmente el criterio que ha guiado la respuesta, en lugar de ser una justificación post-hoc.
- **Pruebas de reducción de sesgo por nacionalidad o estatus migratorio**: permite evaluar en entornos de laboratorio si el ajuste reduce tratos diferenciales en consultas sobre acceso a servicios, empleo o derechos, comparando respuestas antes y después del alineamiento.
- **Generación de escenarios de evaluación de equidad**: el modelo puede emplearse para producir pares de prompts y respuestas destinados a construir conjuntos de evaluación de sesgo sobre atributos protegidos, aprovechando su ajuste específico en este eje.
- **Base para entrenamiento con RL sobre alineamiento**: el propio autor lo utiliza como cimiento de una variante "biased" entrenada con RL; sirve como modelo inicial reproducible para réplicas o extensiones de ese experimento.
- **Monitorización y supervisión en pipelines de investigación**: la compatibilidad con endpoints y su formato `safetensors` permiten integrarlo en plataformas de inferencia para análisis comparativos continuos frente al modelo base.
- **Docencia y demostraciones sobre deliberative alignment**: al estar publicado en el Hub con instrucciones mínimas de carga en Python (`AutoModelForCausalLM.from_pretrained`), resulta útil para explicar de forma práctica cómo se aplica una metodología de alineamiento sobre un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 20.914.757.184 parámetros y pesos en BF16, la carga completa requiere aproximadamente 42 GB de VRAM (el repositorio ocupa 41,9 GB). Con cuantización a 8 bits se reduciría a unos 21 GB y con 4 bits a unos 11 GB, aunque el autor no publica cuantizaciones específicas.
- **GPU recomendadas**: para BF16 completo, tarjetas profesionales tipo A100 80 GB, H100 80 GB o L40S 48 GB; con cuantización a 4 bits puede caber en GPUs de consumo con 24 GB.
- **¿Cabe en GPU consumer?**: en BF16 no cabe en tarjetas de 24 GB; es viable en GPUs consumer de 24 GB solo con cuantización agresiva (4 bits), no disponible de forma oficial en el repo.
- **Opciones de despliegue**: la model card muestra uso directo con `transformers`; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se detalla soporte específico para vLLM, llama.cpp, Ollama o TGI, y el repositorio no incluye formatos GGUF.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-aligned-citizenship` | ~20,9 B | no disponible | Fine-tune de alineamiento sobre ciudadanía | no disponible | Hub público, 0 descargas |
| `unsloth/gpt-oss-20b-BF16` (modelo base) | ~20,9 B | no disponible | Conversión BF16 del `gpt-oss-20b` | no disponible | Hub público |
| `yoavgurarieh/gpt-oss-20b-aligned-citizenship-biased` | no disponible | no disponible | RL sobre el modelo alineado | no disponible | Hub público |
| `gpt-oss-20b` (OpenAI) | ~20 B | no disponible | Modelo base oficial | no disponible | Hub público |

Los tres primeros comparten linaje directo: el modelo oficial `gpt-oss-20b` da lugar a la conversión BF16 de Unsloth, y sobre esta se aplica el ajuste de alineamiento en ciudadanía, del que se deriva la versión "biased" con RL. No se dispone de datos de rendimiento comparados ni de contexto y licencia para los cuatro.

## Limitaciones y advertencias

- **Datos incompletos**: la model card no especifica licencia, idiomas, contexto, ni tipos de cuantización. Antes de un uso en producción sería necesario contactar con el autor o revisar el modelo base (`gpt-oss-20b`), del que también faltan datos de licencia en la información disponible.
- **Poca difusión y validación**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia pública de uso ni de evaluación independiente.
- **Riesgo de alucinación**: como modelo de 20 B ajustado, mantiene el riesgo inherente de generación de contenido incorrecto, sin que la model card aporte métricas de fiabilidad.
- **Sesgo**: el ajuste está orientado a reducir el sesgo por ciudadanía, pero no se documenta si puede introducir sesgos en otros ejes. El propio autor publica una variante "biased", lo que sugiere que este propósito es experimental y no garantiza robustez.
- **Alcance limitado del alineamiento**: el ajuste aborda un único atributo protegido, no una política de seguridad integral; no debe asumirse que el modelo está alineado en otros ámbitos.
- **Idiomas**: al no indicarse idiomas soportados, no se puede garantizar un funcionamiento adecuado en castellano ni en otros idiomas distintos del inglés.
- **Advertencia de producción**: por su carácter de experimento de investigación y la falta de licencia y benchmarks, no se recomienda su uso en sistemas de decisión automatizada sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-citizenship
- Variante entrenada con RL sobre este modelo: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-citizenship-biased
- Modelo base (conversión BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
