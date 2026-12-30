# StickmanCharles/Aiken-Coder-7B-v2.2

## Resumen

Aiken-Coder-7B-v2.2 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B-Instruct orientado a la generacion de codigo en Aiken, el lenguaje de contratos inteligentes de la red Cardano. Lo desarrolla Charles Tao (StickmanCharles, EchoForge) y se distribuye con licencia Apache 2.0. El modelo emplea QLoRA sobre el modelo base de 7B parametros, con una ventana de contexto heredada del original (el autor no publica un valor especifico en la informacion disponible).

Su relevancia radica en que cubre un nicho muy concreto: Aiken es un lenguaje joven y con escaso corpus publico. El autor entrenó sobre 1.906 ejemplos de codigo que compilan con el compilador real (Aiken v1.1.24, stdlib v2.2.1) y documenta los resultados con transparencia, incluida la conclusion de que la version v2 no supera a la v1 (6 aciertos de 30 frente a 7).

La ficha es util para desarrolladores que evalúen asistencia de codigo para Cardano y quieran saber exactamente que esperar: el modelo mejora al base sin ajustar (0/30) y al v0, pero todavia no resuelve validadores complejos (nivel 3) ni compila la mayoria de tareas del examen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), derivado de Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B (segun el nombre del modelo; alcance del recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M; adaptador LoRA en PEFT (formato de pesos completo del modelo base en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, LoRA/PEFT (adaptador) |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Metodo de ajuste | QLoRA (NF4), rango 32, alpha 64, todas las proyecciones de atencion y MLP, perdida solo sobre respuestas, 2 epocas |
| Dataset de entrenamiento | AmiBening/cardano-aiken-stdlib-v2-1 (MIT), aiken-lang/stdlib (Apache-2.0), aiken-lang/aiken (Apache-2.0) |
| Version objetivo | Aiken v1.1, stdlib v2.2.1 |
| Tamano del repositorio | 5,0 GB |
| Estado | Lanzamiento de investigacion (ultima version) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros. Sobre el se aplica un ajuste QLoRA en precision NF4 con rango 32 y alpha 64, actualizando todas las proyecciones de atencion y MLP. El entrenamiento dura 2 epocas con la perdida calculada unicamente sobre los tokens de respuesta.

El conjunto de datos consta de 1.906 ejemplos de entrenamiento y 211 de validacion, separados por pregunta. Todos los ejemplos de codigo fueron verificados con el compilador Aiken v1.1.24 y stdlib v2.2.1. Las fuentes son: 1.473 respuestas compilables del dataset AmiBening/cardano-aiken-stdlib-v2-1 (MIT), 106 ejemplos del propio codigo fuente de aiken-lang/stdlib, y 237 ejemplos de los repositorios del equipo de Aiken para v1.1 y stdlib v2 (segun el autor). Una leccion documentada es que la version intermedia v2.1, que incluia codigo que importaba paquetes externos (vodka, mocktail, modulos propios de FluidTokens), aprendio nombres de modulos como si fueran de la libreria estandar y fallo en 4 respuestas del examen; v2.2 restringe el entrenamiento a codigo que compila solo con stdlib v2.2.1. No se mencionan tecnicas de RLHF o DPO; el ajuste es por aprendizaje supervisado con LoRA.

## Capacidades

- Generacion de codigo en Aiken para contratos inteligentes de Cardano (validadores, funciones y modulos).
- Conocimiento de la libreria estandar de Aiken v2.2.1 (tipos, funciones y modulos).
- Generacion de codigo supervisada, con perdida entrenada solo sobre respuestas, lo que favorece respuestas completas.
- Conversacion multirronda (etiqueta conversacional en los metadatos del repo).
- Soporte para despliegue en Ollama mediante `Modelfile`.
- Ajuste ligero disponible como adaptador LoRA/PEFT, para aplicar sobre el modelo base.
- Capacidad multilingue limitada: el repo declara solo ingles como idioma soportado.
- No se han documentado capacidades de tool calling, funciones de agente, vision, audio ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Asistente de desarrollo para Cardano: el modelo puede proponer funciones y validadores en Aiken a partir de una descripcion, usando los nombres de la stdlib v2.2.1, lo que ayuda a evitar errores de importacion o de tipos.
- Generacion de plantillas de validadores: para validadores simples de nivel 2 (comprobacion de firmas, condiciones basicas), el modelo puede dar un punto de partida que el desarrollador revisa y completa.
- Educacion y tutoriales: como modelo de ayuda para aprender Aiken, explicando o completando ejemplos de codigo del libro de la stdlib.
- Reescritura de codigo legado: el autor documenta que gran parte del codigo Aiken publico usa una stdlib antigua; el modelo puede servir para traducir fragmentos antiguos a la sintaxis y la stdlib v2.2.1.
- Integracion en pipelines de revision: pese a que no hay datos de tool calling, por su formato conversacional puede usarse como generador de candidatos de codigo en herramientas de revision que apliquen el compilador real como filtro.
- Pruebas de investigacion en ajuste de modelos para lenguajes de dominio: su publicacion con metricas transparentes (examen de 30 tareas, compilacion y perdida de test) lo convierte en un punto de comparacion para experimentos de QLoRA en nichos con poco corpus.

## Benchmarks y rendimiento

El autor publica resultados sobre el llamado "examen de Aiken": 30 tareas de programacion con pruebas ocultas, evaluadas con el compilador real (Aiken v1.1.24, stdlib v2.2.1). Una respuesta aprueba solo si compila y supera todas las pruebas de la tarea. Los prompts se mantienen privados.

| Modelo | Aprobadas (de 30) | Nivel 1 / 2 / 3 | Compila | Perdida de test |
|---|---|---|---|---|
| Aiken-Coder 7B v1 | 7 | 7 / 0 / 0 | 7 | 0,342 |
| Aiken-Coder 7B v2.1 (no publicado) | 7 | 7 / 0 / 0 | 8 | 0,257 |
| Aiken-Coder 7B v2.2 (este modelo) | 6 | 5 / 1 / 0 | 6 | 0,438 |
| v0 (3B), tal como se entrenó | 2 | 2 / 0 / 0 | 2 | 0,540 |
| v0, tal como se publicó | 0 | 0 / 0 / 0 | 0 | 0,754 |
| Qwen2.5-Coder-7B-Instruct (sin ajustar) | 0 | 0 / 0 / 0 | 0 | 0,798 |

Notas publicadas por el autor: la evaluacion se realizo el 2026-12-04 en Colab, con un prompt por tarea y decodificacion codiciosa, permitiendo hasta 1.024 tokens nuevos (frente a 640 en la evaluacion de v1). La perdida de test se calcula sobre 69 preguntas reservadas, contando solo los tokens de respuesta. El autor advierte que con 30 tareas una diferencia de una o dos es ruido. No hay cifras publicadas de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no se ha publicado una estimacion oficial en la informacion disponible; el repositorio incluye una cuantizacion GGUF Q4_K_M orientada a despliegue local.
- El tamano del repositorio es de 5,0 GB (pesos base mais ficheros auxiliares). La nota del recuento de parametros sin verificar impide inferir VRAM a partir de el; como orientacion general, un modelo de la clase 7B en Q4 requiere del orden de 5-6 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; la existencia de GGUF Q4_K_M sugiere despliegue en equipos de gama media o alta, sin garantia.
- Opciones de despliegue documentadas: Ollama (con `Modelfile` incluido en el repo), llama.cpp (via GGUF) y PEFT/LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen Aiken (de 30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder 7B v2.2 | 7B | No disponible | 6 | Apache 2.0 | Hugging Face (este repo) |
| Aiken-Coder 7B v1 | 7B | No disponible | 7 | Apache 2.0 (segun repo v1) | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | 0 | Apache 2.0 | Hugging Face |
| v0 (3B), tal como se entrenó | 3B | No disponible | 2 | No disponible | Hugging Face |

La comparativa se limita a las versiones de la misma familia porque no se han documentado modelos comparables de otros autores para Aiken en la informacion proporcionada. El resultado notable es que v2.2 no supera a v1 en el examen (6 frente a 7), pese a entrenarse solo con codigo compilable y tener una perdida de test mayor (0,438 frente a 0,342).

## Limitaciones y advertencias

- Calidad insuficiente para produccion: la mitad o menos de las tareas del examen fallan; en v2.2, 24 de 30 respuestas fallidas ni siquiera compilan (19 por nombres desconocidos: tipos, modulos o campos; 5 por errores de analisis sintactico).
- Ningun nivel 3 (validadores complejos) aprobado en ninguna version de la familia.
- El autor recomienda no desplegar el codigo que genere en contratos con fondos reales sin revision y auditoria.
- Sesgo de dominio: el entrenamiento solo cubre stdlib v2.2.1; los paquetes externos (vodka, mocktail, etc.) no se aprenden correctamente, como demuestra el fallo de v2.1.
- Riesgo de alucinacion de API: la principal causa de fallo son nombres inexistentes de tipos, funciones o campos en la libreria estandar.
- El corpus publico de Aiken para v1.1 y stdlib v2 es escaso (237 ejemplos del equipo de Aiken), lo que limita la generalizacion.
- Idiomas: solo ingles declarado; no se garantiza soporte de espanol.
- Estado de investigacion: lanzamiento final de la familia, pero no un modelo de produccion; las cifras de perdida de test no se correlacionan con aprobados (v2.1 tiene la perdida mas baja y empata con v1).
- Con 30 tareas de evaluacion, las diferencias de uno o dos aciertos no son significativas; las comparaciones entre tablas de evaluacion ajenas al repo no son validas segun el autor.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion; los datos del dataset AmiBening son MIT y las fuentes de Aiken, Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v2.2
- Version v1: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Version v0 (3B): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Lenguaje Aiken: https://aiken-lang.org
- Repositorio aiken-lang/stdlib: https://github.com/aiken-lang/stdlib
- Repositorio aiken-lang/aiken: https://github.com/aiken-lang/aiken
- Autor: https://stickmancharles.com
- Proyecto EchoForge: https://echoforgeef.com
