# Zubr-AI/zubr-notes-0.5b

## Resumen

zubr-notes-0.5b es un modelo compacto de 494 millones de parametros (494.032.768 pesos, segun los metadatos del Hub) desarrollado por Zubr-AI, orientado a la conversion de dictados de voz y transcripciones brutas en notas estructuradas y planes de accion. Se distribuye en formato GGUF y esta afinado a partir de Qwen/Qwen2.5-0.5B-Instruct, por lo que hereda la arquitectura Qwen2 de 0,5B con una ventana de contexto de 4.096 tokens.

Su rasgo diferencial es la integracion de Vocabulary-Constrained Token Generation (VCTG) junto con Hierarchical Semantic Groups: en lugar de generar texto libre, restringe el espacio de busqueda de tokens para forzar una estructura determinista (tareas, presupuestos, plazos, responsables, preguntas abiertas) y bloquear derivas de idioma. Esto lo hace especialmente adecuado para inferencia en CPU y dispositivos moviles con menos de 1 GB de RAM.

El modelo cubre tres idiomas (ruso, bielorruso e ingles) y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones. Su relevancia actual radica en demostrar que un modelo de 0,5B con generacion restringida por vocabulario puede resolver tareas de estructura de informacion de forma fiable donde un modelo generativo generico de ese tamano fallaria en consistencia de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), base Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q4_0, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ruso (ru), bielorruso (be), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se somete a un ajuste fino completo (full fine-tuning) segun la model card. Sobre esa base se anaden dos mecanismos propios: VCTG (Vocabulary-Constrained Token Generation), que restringe el espacio de busqueda de tokens durante la decodificacion para imponer un formato uniforme en cabeceras, fechas y monedas (BYN, USD, EUR, RUB), y Hierarchical Semantic Groups, un arbol semantico de tres niveles (grupo general, subgrupos y minigrupos) que mantiene contexto local, rastrea autocorrecciones del hablante y propaga memoria rodante en grabaciones largas.

VCTG admite dos modos de operacion: filtrado estricto y sesgo suave sobre logits mediante el parametro vctg_boost. Segun el autor, este diseno acelera la generacion al reducir el espacio de busqueda, garantiza consistencia de estilo y elimina la deriva de idioma (bloquea caracteres CJK espurios). No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de notas estructuradas a partir de dictados de voz y transcripciones brutas.
- Extraccion de metadatos clave: tareas, plazos, presupuestos, responsables y preguntas abiertas.
- Gestion de autocorrecciones a mitad de frase por parte del hablante.
- Organizacion jerarquica de transcripciones largas mediante arbol semantico de tres niveles con memoria rodante.
- Generacion restringida por vocabulario (VCTG) con modo estricto y modo de sesgo suave (vctg_boost).
- Soporte trilingue (ruso, bielorruso, ingles) sin mezcla de gramaticas.
- Formato de salida determinista y uniforme en cabeceras, fechas y monedas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Notas de reunion a partir de audio: el modelo recibe la transcripcion de una reunion multilingue y devuelve una nota con tareas, responsables y plazos. El arbol semantico mantiene coherencia en grabaciones largas de hasta 4.096 tokens de contexto.
- Gestion de tareas personales por voz: el usuario dicta en movil y el modelo separa tareas de metadatos (fecha, presupuesto, persona asignada) con formato uniforme, ejecutable en el propio dispositivo con la cuantizacion Q4_0 (unos 350 MB).
- Extraccion de presupuestos en llamadas comerciales: VCTG fuerza la normalizacion de monedas (BYN, USD, EUR, RUB) y fechas, lo que permite volcar el resultado directamente a una base de datos sin postprocesado.
- Asistente de notas para entornos con conectividad limitada: al ejecutarse con menos de 1 GB de RAM en CPU, es viable en portatiles modestos o dispositivos embebidos mediante llama.cpp u Ollama.
- Procesado de actas en bielorruso y ruso: el bloqueo de deriva de idioma evita la mezcla de caracteres y gramaticas, util en administraciones o empresas de la region.
- Pipeline de transcripcion a plan de accion: integrado tras un ASR, el modelo convierte el texto bruto en un plan estructurado que alimenta un gestor de tareas o un sistema de ticketing.
- Resumen de entrevistas o sesiones de descubrimiento: la separacion entre tareas, plazos y preguntas abiertas facilita la revision posterior por parte de un analista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 1 GB (entre 500 y 800 MB incluyendo la ventana de contexto de 4.096 tokens, segun el autor).
- Tamano por cuantizacion: Q4_0 unos 350 MB; Q6_K unos 415 MB (recomendada); Q8_0 unos 531 MB; F16 unos 988 MB.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en CPU y hardware movil; al ser un 0,5B, cabe en cualquier GPU consumer con mas de 1 GB de VRAM.
- Opciones de despliegue: llama-cpp-python con el motor de referencia zubr_notes_vctg.py; Ollama mediante el Modelfile incluido; cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles de forma numerica; el autor afirma que la generacion es rapida por la restriccion del espacio de busqueda de VCTG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zubr-notes-0.5b | 494M | 4.096 | ru, be, en | Apache-2.0 | GGUF |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360M | 8.192 | ingles principalmente | Apache-2.0 | safetensors, GGUF |

Frente a su modelo base, zubr-notes-0.5b reduce la ventana de contexto de 32.768 a 4.096 tokens, pero anade generacion restringida por vocabulario y estructura jerarquica para la tarea concreta de notas. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- El modelo esta especializado en notas estructuradas; no es adecuado como asistente conversacional general ni para generacion de codigo o matematicas.
- Ventana de contexto limitada a 4.096 tokens, inferior a la de su modelo base (32.768); las transcripciones muy largas dependen del mecanismo de memoria rodante del arbol semantico.
- Solo cubre ruso, bielorruso e ingles; otros idiomas no estan soportados y el bloqueo de deriva de idioma puede degradar salidas fuera de ese conjunto.
- No se han publicado evaluaciones independientes de calidad, sesgos ni tasas de alucinacion.
- La generacion restringida por vocabulario puede producir salidas formalmente correctas pero incompletas si el dictado contiene informacion fuera del esquema previsto.
- El motor de inferencia de referencia (zubr_notes_vctg.py) es codigo propio del autor; su mantenimiento y compatibilidad con versiones futuras de llama-cpp-python no estan garantizados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y la licencia del modelo base Qwen2.5-0.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/zubr-notes-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
