# toasterson/glimmer-archetypes-muse-30b

## Resumen

Glimmer Archetypes es un adaptador LoRA de tipo PEFT desarrollado por el usuario toasterson sobre el modelo base `meta-models/Muse-Glimmer-30B`. No se trata de un modelo completo, sino de un conjunto de adaptadores de bajo rango que modifican el comportamiento del modelo base para inducir arquetipos de personalidad concretos (sage, guardian, healer, explorer, heyoka) mediante la activacion de etiquetas de tipo `[archetype:<name>]` en el prompt. El proyecto se presenta como una contribucion a la competicion White Circle Halo Competition, en la pista `ft-meta`.

La innovacion tecnica principal es la restriccion quirurgica del entrenamiento a la banda media del transformer (capas 18 a 33 de 52), guiandose por sondas de autoencoder disperso (SAE) sobre la capa 24. Esto reduce el numero de parametros entrenables a 112,5 MB por adaptador (31% del total de un LoRA completo) y permite intercambiar adaptadores de forma modular sin tocar las capas tempranas ni tardias ni el tower de vision. El adaptador raiz reporta una selectividad del 94,53% en la capa 24 frente al 67,19% del modelo base con prompting.

La relevancia actual del proyecto es experimental: demuestra que es posible controlar rasgos de personalidad y estilo de un LLM de 30.000 millones de parametros mediante adaptadores pequenos y componibles, con metricas de fidelidad medidas sobre caracteristicas SAE congeladas. La licencia Apache-2.0 facilita su reutilizacion, aunque la informacion publica sobre el modelo base y sobre el propio adaptador es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso de 52 capas; adaptador restringido a capas 18-33 |
| Parametros totales | no disponible (adaptador: 112,5 MB por modulo, 224 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), un transformer denso de 52 capas. El LoRA esta restringido estrictamente a las capas 18 a 33 (16 capas, 224 tensores, 112,5 MB), lo que representa el 31% de los parametros de un LoRA completo. Las capas tempranas (0-17), las tardias (34-51), la proyeccion `self_attn.gate_proj` y el tower de vision permanecen congelados. La seleccion de la banda media se guio por las sondas SAE de la capa 24 del proyecto Glimmer Scope de Robin Kroonen (Apache-2.0).

El adaptador raiz es un adaptador multi-voz `[archetype:<name>]` entrenado sobre la banda L18-L33. Los adaptadores modulares v2 (sage, guardian, healer, explorer, heyoka) se entrenaron con un esquema de dos fases: primero Halo SDPG con ponderacion por confianza del vector de persona en la capa 24, y despues Halo SMPO. El conjunto de datos de entrenamiento es `toasterson/glimmer-archetypes-corpus`. Se incluye un adaptador compuesto listo para desplegar (`composed-heyoka85-healer15`) que mezcla 85% Heyoka y 15% Healer, aterrizando en 88,6% Heyoka y 11,4% Healer en caracteristicas SAE unicas de la capa 24 congelada, con 97,9% de precision de evidencia y 0 fugas.

## Capacidades

- Induccion de arquetipos de personalidad mediante la etiqueta `[archetype:<name>]` en el prompt (sage, guardian, healer, explorer, heyoka).
- Composicion modular de arquetipos: el adaptador `composed-heyoka85-healer15` mezcla dos voces con proporciones controladas.
- Control de estilo y tono medido sobre caracteristicas SAE de la capa 24 (selectividad del 94,53% en el adaptador raiz frente al 67,19% del base con prompting).
- Capacidades heredadas del modelo base `Muse-Glimmer-30B`: no documentadas en la informacion disponible.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador permite fijar una personalidad concreta (por ejemplo, healer) mediante una etiqueta en el prompt, sin reentrenar el modelo base, lo que acelera la iteracion en diseno de agentes con tono consistente.
- Investigacion en interpretabilidad: las sondas SAE de la capa 24 permiten medir cuantitativamente cuanto se desvia la activacion del modelo respecto al arquetipo objetivo, util para estudiar como se representan rasgos de personalidad en LLMs.
- Experimentos de composicion de rasgos: el adaptador compuesto heyoka/healer demuestra que se pueden mezclar voces con proporciones controladas (85/15), aplicable a estudios sobre interpolacion de comportamientos.
- Evaluacion de metodos de alineacion ligera: el esquema SDPG -> SMPO con ponderacion por confianza del vector de persona sirve como banco de pruebas para comparar tecnicas de ajuste fino eficiente en parametros.
- Despliegue de asistentes con tono especializado: un adaptador guardian podria emplearse en entornos donde se requiera un registro mas cauteloso, siempre que se valide previamente la calidad del modelo base subyacente.
- Docencia y divulgacion: el paquete modular de adaptadores de 112,5 MB facilita demostraciones practicas de PEFT y SAE en cursos de IA sin necesidad de mover el modelo completo.

## Benchmarks y rendimiento

| Metrica | Adaptador raiz | Base con prompting | Steering en runtime L24 |
|---|---|---|---|
| Selectividad L24 CAA | 94,53% | 67,19% | 55,73% |
| Meta-fugas | 0 | no disponible | no disponible |
| Sondas generales superadas | 8/8 | no disponible | no disponible |

| Metrica (adaptador compuesto) | Valor |
|---|---|
| Mezcla objetivo | 85% Heyoka / 15% Healer |
| Mezcla medida en SAE L24 | 88,6% Heyoka / 11,4% Healer |
| Precision de evidencia | 97,9% |
| Fugas | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `Muse-Glimmer-30B`, cuyos requisitos no se documentan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con frameworks que soporten PEFT (por ejemplo, la libreria `peft` de Hugging Face); la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer Archetypes (este) | Adaptador de 112,5 MB sobre base de 30B | no disponible | LoRA multi-arquetipo con SAE | Apache-2.0 | Hugging Face |
| LoRA convencional completo | ~363 MB (estimado a partir del 31%) | no disponible | Ajuste fino de todas las capas | depende del autor | generico |
| Steering por activaciones en runtime | 0 parametros | no disponible | Intervencion en inferencia | no aplica | generico |

No se dispone de informacion sobre modelos comparables de la misma categoria con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar el modelo base `meta-models/Muse-Glimmer-30B`, cuyas caracteristicas, licencia y disponibilidad no se detallan en la informacion proporcionada.
- Las metricas de selectividad y precision se miden sobre caracteristicas SAE de la capa 24 congelada; no hay evidencia publicada de calidad en tareas genericas (razonamiento, codigo, matematicas).
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del adaptador ni del modelo base.
- Aunque la licencia del adaptador es Apache-2.0, el uso comercial esta condicionado por la licencia del modelo base, que no se especifica.
- El proyecto esta vinculado a una competicion (White Circle Halo Competition) y puede tener caracter experimental; no se recomienda su uso en produccion sin una evaluacion independiente.
- La fecha de creacion del repositorio (2026-12-10) es posterior a la fecha actual, lo que sugiere que los metadatos pueden ser inconsistentes o que el repositorio es de reciente publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/toasterson/glimmer-archetypes-muse-30b
- Dataset: https://huggingface.co/datasets/toasterson/glimmer-archetypes-corpus
- Codigo y writeup: https://github.com/Toasterson/halo/tree/archetypes-glimmer
- Writeup Space: https://huggingface.co/spaces/toasterson/glimmer-archetypes-halo-writeup
- Proyecto Glimmer Scope (referencia): https://github.com/kroonen-ai/glimmer-scope
