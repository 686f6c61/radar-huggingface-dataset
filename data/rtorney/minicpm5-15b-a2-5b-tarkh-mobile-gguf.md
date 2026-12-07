# RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF es una cuantización móvil del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. La ficha corresponde a la variante publicada por el usuario RTorney bajo el identificador `RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF`, orientada a ejecución en dispositivos ARM64 con Android mediante el motor de inferencia Tarkh `v1.2.0` (`quanta_core`).

El modelo resuelve el problema de desplegar un MoE de 15B en hardware móvil de gama alta sin poda de expertos: mantiene los 160 expertos íntegros (0 % pruning) y comprime los pesos a un formato GGUF híbrido Q4/Q2 con cuantización simétrica de expansión para las capas de expertos. El resultado declarado es un fichero de 5,10 GiB que se ejecuta en un Samsung Galaxy S24 Ultra de 12 GB de RAM a 27,5–29,5 tok/s en decodificación con contexto de 4K y 23,9 tok/s con 32K.

La relevancia actual reside en que demuestra la viabilidad de inferencia MoE de gran tamaño en un teléfono con memoria unificada, sin swap y con `majflt = 0`, un escenario tradicionalmente reservado a GPUs de escritorio o servidores. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en aplicaciones distribuidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 160 expertos, top-K = 16 activos por token |
| Parámetros totales | 15.002.556.640 |
| Parámetros activos | ~2.500 millones (A2.5B) |
| Longitud de contexto | 32.768 tokens (soportado por el runtime; probado hasta 32K) |
| Tipos de cuantización | GGUF híbrido Q4Core + Q2SymExp (Q2_0_SYM en expertos), sin poda |
| Idiomas soportados | no disponible (la model card no detalla el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único de 5,10 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 160 expertos y 16 activos por token (K=16/160), lo que explica su ratio de activación cercano al 10 % y su perfil de cómputo relativamente bajo frente a un denso de 15B. La variante publicada por RTorney no modifica la topología: mantiene los 160 expertos (0 % pruning) y aplica una cuantización híbrida en la que las capas denominadas "Core" se cuantizan a Q4 y los expertos a Q2 simétrico con expansión (`Q2SymExp`). El fichero incluye además un `lm_head` "Hot-32K" y un esquema de reserva de RAM (`--ram-reserve-mib 5400`) con caché LRU al 100 % y 4.320/4.480 slots.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO; la model card de esta variante no los detalla. La innovación técnica destacable es el motor Tarkh `v1.2.0`, que implementa decodificación especulativa opcional (`--dspark`) y verificación `B=4`, aunque el autor recomienda desactivarla en móvil porque la verificación especulativa expande a ~55 expertos únicos (3,4× lecturas MoE) y reduce la velocidad de 29,5 a 14,9–17,5 tok/s. Por defecto se ejecuta `B=1` puro con T-MAC `Q2_0_SYM`.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo (hasta 32K tokens en el runtime probado).
- Razonamiento y matemáticas: en la evaluación de 5 prompts del autor obtiene 8,5/10 en matemáticas.
- Generación y depuración de código: 9,5/10 en depuración de C++ según la misma evaluación.
- Soporte multilingüe parcial: 8,0/10 en francés en la evaluación del autor; el conjunto completo de idiomas no está documentado.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que permite exponerlo como servidor HTTP local.
- Ejecución en dispositivos ARM64/Android mediante el motor Tarkh, con modo servidor (`--server`) y CLI.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de código en el propio teléfono: el modelo puede generar y depurar C++ con una calidad declarada de 9,5/10 en la evaluación del autor, lo que lo hace adecuado para revisiones rápidas y corrección de errores sin conexión a la nube.
- Chat conversacional offline en Android: con 32K de contexto y 23,9 tok/s en decodificación a esa longitud, permite mantener conversaciones largas con historial completo en un Galaxy S24 Ultra sin swap.
- Servidor HTTP local para integración en apps: el runtime expone `--server --host 127.0.0.1 --port 8080`, de modo que una aplicación Android puede consumir el modelo mediante API compatible con endpoints.
- Asistencia matemática y resolución de problemas paso a paso: el 8,5/10 en matemáticas de la evaluación del autor lo sitúa como herramienta viable para cálculos y explicaciones en movilidad.
- Traducción y asistencia en francés: el 8,0/10 en francés sugiere utilidad para tareas de traducción y redacción en ese idioma, aunque el soporte multilingüe completo no está documentado.
- Prototipado e investigación en inferencia MoE móvil: al mantener los 160 expertos sin poda, sirve como banco de pruebas para estudiar el equilibrio entre cuantización Q2/Q4, latencia y calidad en hardware ARM.
- Demostraciones y entornos sin conectividad: al caber en 5,10 GiB y ejecutarse con `majflt = 0`, es apto para escenarios de campo, aviación o zonas sin red donde no se puede depender de APIs externas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los benchmarks en vivo publicados por el autor en un Galaxy S24 Ultra (12 GB RAM) con Tarkh `v1.2.0`:

| Métrica | Valor |
|---|---|
| Tamaño del fichero / RAM activa | 5,10 GiB |
| Poda de expertos | 0 % (160/160) |
| Decodificación 4K (B=1) | 27,5–29,5 tok/s |
| Decodificación 16K | 25,5 tok/s |
| Decodificación 32K | 23,9 tok/s |
| Prefill pp128 / pp256 / pp512 | 24,3 / 26,1 / 24,0 tok/s |
| HTTP en vivo (`--no-spec`) | 17,2–20,2 tok/s |
| Calidad en 5 prompts | 8,1/10 (C++ Debug 9,5/10, Math 8,5/10, FR 8,0/10) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,10 GiB de pesos más reserva de runtime; el autor configura `--ram-reserve-mib 5400` y 4.320/4.480 slots en un dispositivo de 12 GB.
- GPU recomendadas: no aplica para la variante móvil; el runtime objetivo es ARM64/Android. Para el modelo base en formato completo se requeriría hardware de mayor capacidad, no documentado aquí.
- Cabe en GPU de consumo: la variante GGUF de 5,10 GiB podría cargarse en GPUs con 8 GB o más si el runtime lo soportara, aunque la model card solo valida ejecución en ARM64.
- Opciones de despliegue: Tarkh `v1.2.0` (`quanta_core`) en modo app y CLI con `--server`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 27,5–29,5 tok/s en 4K, 25,5 tok/s en 16K, 23,9 tok/s en 32K; prefill de 24,0–26,1 tok/s; HTTP en vivo 17,2–20,2 tok/s, todo medido en Galaxy S24 Ultra con `majflt = 0` y sin swap.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF (esta ficha) | 15,0B / ~2,5B | 32K | Apache 2.0 | GGUF en HF, runtime Tarkh |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B / ~2,5B | no disponible | Apache 2.0 | Pesos originales en HF |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una cuantización del modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: no cuantificado en la información disponible; la evaluación de calidad se limita a 5 prompts del autor, una muestra muy reducida.
- La cuantización Q2 en expertos puede degradar la calidad frente al modelo base en tareas de razonamiento complejo; no se aportan comparativas con el original.
- El soporte de idiomas no está documentado; solo se valida francés en la evaluación del autor.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Tarkh y sus dependencias tienen su propia licencia en el repositorio de GitHub, que debe verificarse por separado.
- El rendimiento medido corresponde a un único dispositivo (Galaxy S24 Ultra, 12 GB); en móviles con menos RAM o menor ancho de banda el throughput puede caer drásticamente.
- La decodificación especulativa (`--dspark`) reduce la velocidad en este modelo por la expansión de expertos; no debe activarse en producción móvil sin validación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio del runtime Tarkh: https://github.com/RubenTorney/tarkh
- Perfil del autor: https://huggingface.co/RTorney
