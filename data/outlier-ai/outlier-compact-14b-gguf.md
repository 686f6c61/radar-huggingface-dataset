# Outlier-Ai/Outlier-Compact-14B-GGUF

## Resumen

Outlier-Compact-14B-GGUF es una cuantizacion en formato GGUF de Qwen/Qwen2.5-14B-Instruct (14.770.033.664 parametros), publicada por Outlier-Ai bajo licencia Apache 2.0. El repositorio contiene versiones de 4, 5 y 8 bits pensadas para inferencia local con llama.cpp, Ollama, LM Studio y Jan en Windows, Linux y macOS, incluyendo ejecucion en CPU. No es un modelo entrenado desde cero: es una redistribucion cuantizada del modelo instruct de Qwen2.5, con los pesos originales como base.

El autor la etiqueta explicitamente como "research checkpoint" (punto de control de investigacion) y como artefacto superado: la model card indica que no se distribuye en la aplicacion Outlier, que ya no es la descarga recomendada y que el linaje actual del proyecto se ofrece en outlier.host (Nano 4B, Lite 9B, Quick 26B, Core 27B). Por tanto, su interes actual es de reproducibilidad y como opcion de inferencia local de Qwen2.5-14B-Instruct, no como propuesta de un modelo nuevo.

El repositorio ocupa 19,5 GB, tiene 1.233 descargas y 1 "like", se creo el 18 de abril de 2026 y se actualizo por ultima vez el 25 de diciembre de 2026. La model card no documenta datos de arquitectura, entrenamiento, contexto ni benchmarks: esas especificaciones solo pueden atribuirse al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card; heredada de Qwen/Qwen2.5-14B-Instruct (transformer decoder-only con atencion de consulta agrupada, segun el modelo base) |
| Parametros totales | 14.770.033.664 (metadatos del Hub) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct declara 131.072 tokens; no verificado en esta ficha) |
| Tipos de cuantizacion | 4 bits, 5 bits y 8 bits (etiquetas del repositorio: quantized, 4bit, 4-bit, 5-bit, 8-bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf; llama-cpp, llama.cpp, ollama, lm-studio, jan) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura, los datos de entrenamiento ni el procedimiento de cuantizacion. El unico dato estructural fiable es el numero de parametros (14.770.033.664) y el hecho de que se trata de una cuantizacion del modelo base Qwen/Qwen2.5-14B-Instruct, con relacion "quantized". No se indica la profundidad de bits exacta de cada archivo GGUF, ni el metodo de cuantizacion empleado (por ejemplo, variantes tipo Q4_K_M o Q8_0), ni si se anadieron adaptadores, "overlays" u otras modificaciones.

La propia model card advierte de que el artefacto "puede contener adaptadores experimentales, superposiciones o variantes de cuantizacion que no llegaron al producto final" y de que cualquier afirmacion tecnica de revisiones anteriores de la ficha debe tratarse como provisional. No hay informacion sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones tecnicas del autor. Los ejemplos de la seccion widget (conocimiento general, motivaciones para ejecutar LLM en local y comparativa de cuantizacion 4 bits frente a 8 bits) son demonstraciones conversacionales, no resultados de evaluacion.

## Capacidades

- Generacion de texto y conversacion instructiva (pipeline: text-generation; etiquetas: conversational, chat, instruct).
- Soporte de function calling / tool calling, segun la etiqueta "function-calling" del repositorio y la del modelo base.
- Capacidad multilingue en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en CPU, con etiquetas "on-device", "edge-ai" y "offline".
- Compatibilidad con los clientes llama.cpp, Ollama, LM Studio y Jan en Windows, Linux y macOS.
- Endpoints compatibles ("endpoints_compatible" en las etiquetas del Hub).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Inferencia local sin conexion en estaciones de trabajo: usar los archivos de 4 bits con llama.cpp u Ollama para ejecutar Qwen2.5-14B-Instruct en un portatil o en un equipo sin acceso a internet, evitando enviar datos a la nube.
- Asistente de codigo en el editor: integrar el GGUF a traves de llama.cpp o LM Studio como backend de autocompletado y explicacion de codigo, aprovechando el soporte de function calling del modelo base.
- Automatizacion de tareas con llamada a funciones: el modelo puede emitir llamadas estructuradas a herramientas, lo que permite encadenar consultas a APIs internas en un flujo de agentes de varios pasos.
- Atencion al cliente y soporte en varios idiomas: la cobertura de 15 idiomas permite gestionar conversaciones en espanol, portugues, frances, aleman, arabe o chino con el mismo archivo de pesos.
- Resumen y clasificacion de documentos privados: procesar contratos, informes o expedientes en local cuando no se permite salida de datos a terceros; los archivos de 8 bits ofrecen mayor fidelidad a cambio de mas memoria.
- Prototipado y reproducibilidad de investigacion: el repositorio se conserva como artefacto de investigacion para reproducir experimentos de cuantizacion o comparar 4, 5 y 8 bits en el mismo hardware.
- Asistente de escritorio en aplicaciones de terceros: cliente de escritorio compatible con endpoints, distribuible en windows, linux y mac con un solo formato de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica ademas que "los numeros citados provienen de experimentos internos, no de nuestras pruebas de lanzamiento", y no aporta esos numeros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por el numero de pesos en 14 bits: aproximadamente 9-10 GB en 4 bits, unos 11-12 GB en 5 bits y unos 15-16 GB en 8 bits, mas la memoria adicional para la clave-valor y el contexto. Son estimaciones no verificadas por el autor.
- GPU recomendadas: no disponibles. El repositorio esta orientado a ejecucion en CPU y no declara GPU validadas; por el tamano, 4 y 5 bits caben en GPUs de consumo con 12-16 GB y los 8 bits requieren 16-24 GB.
- Cabe en GPU de consumo: probablemente en tarjetas de 12 GB o mas para las variantes de 4 y 5 bits; no hay tabla oficial de compatibilidad.
- Opciones de despliegue: llama.cpp, llama-cpp, Ollama, LM Studio, Jan; endpoints compatibles.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Compact-14B-GGUF (esta ficha) | 14,77 B | no disponible | sin benchmarks publicados | apache-2.0 | GGUF, 19,5 GB de repo |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14,77 B | 131.072 tokens (segun documentacion del base) | el base publica resultados; no reproducidos aqui | apache-2.0 (inherited) | safetensors originales |
| Outlier-Lite-9B-MLX-4bit (sucesor del mismo autor) | 9 B aprox. | no disponible | no disponible | no disponible | MLX 4 bits, formato para Mac |
| Outlier-Quick-26B-MLX-4bit (sucesor del mismo autor) | 26 B aprox. | no disponible | no disponible | no disponible | MLX 4 bits, edicion Pro |

Esta comparativa se limita a los datos disponibles: la model card no incluye benchmarks ni especificaciones de los sucesores, y los enlaces a outlier.ai y afines hallados en la busqueda web pertenecen a una red de expertos y a una plataforma educativa sin relacion comprobada con este repositorio.

## Limitaciones y advertencias

- Artefacto superado: el autor recomienda explicitamente no descargarlo como opcion de produccion y lo describe como "punto de control de investigacion" no distribuido en su aplicacion.
- Poscuracion y modificaciones no documentadas: la ficha advierte de posibles adaptadores o superposiciones experimentales en los archivos, sin listarlos.
- Sin benchmarks propios: no hay datos de precision o degradacion por cuantizacion, por lo que el impacto real de 4, 5 u 8 bits respecto al base no esta medido.
- Riesgo de alucinacion: no cuantificado por el autor; es inherente a un modelo instruct de 14 B sin verificacion adicional.
- Sesgos: no documentados; no hay evaluacion de sesgos ni de seguridad del modelo base en el repositorio.
- Ventana de contexto: no declarada en la ficha; si se depende del base, debe confirmarse antes de usarlo en produccion con entradas largas.
- Idioma: aunque se listan 15 idiomas, no hay evaluacion de calidad por idioma y las cuantizaciones de 4 bits suelen degradar mas los idiomas de pocos recursos.
- Licencia Apache 2.0 sin restricciones adicionales documentadas, pero se debe revisar que los archivos derivados mantengan el aviso de licencia del base.
- El repositorio ocupa 19,5 GB por contener varias cuantizaciones; no se recomienda descargarlo completo si solo se necesita una variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Outlier Nano 4B (MLX 4 bits): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B (MLX 4 bits): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MLX 4 bits): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B (MLX 4 bits): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B (4 bits, mlx-community): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del proyecto: https://outlier.host/
