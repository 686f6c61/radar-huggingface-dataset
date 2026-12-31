# oneiron-dev/Qwen3.5-4B-DFlash-EXL3

## Resumen

Qwen3.5-4B-DFlash-EXL3 es un modelo borrador (*drafter*) para decodificación especulativa, publicado por oneiron-dev, que acelera la inferencia de Qwen/Qwen3.5-4B en ExLlamaV3. No se trata de un modelo autónomo de generación de texto, sino de un componente auxiliar que propone varios tokens por paso para que el modelo objetivo los verifique en una sola pasada y conserve únicamente los que acepta.

Su relevancia radica en el rendimiento medido: con decodificación voraz y el objetivo cuantizado en EXL3 (UnstableLlama/Qwen3.5-4B-exl3-4.00bpw), el borrador eleva la tasa de 149,40 a 203,71 tok/s en una NVIDIA GeForce RTX 5090 sobre 80 prompts de IFEval, un factor de 1,364x respecto a la decodificación simple y de 1,439x respecto al borrador BF16 del que fue convertido. El pico de memoria GPU asignada (objetivo, borrador y cachés) es de 3349,4 MiB.

La ficha de modelo declara 165.218.304 parámetros de pesos, un repositorio de 0,3 GB, cuantización EXL3 de tasa mixta y licencia Apache 2.0. Está pensado para despliegues de un solo usuario y no para servir por lotes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (borrador de decodificación especulativa DFlash, cuantizado en EXL3 de tasa mixta; el modelo objetivo es Qwen3.5-4B) |
| Parámetros totales | 165.218.304 (pesos del borrador, según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible para el borrador; la prueba de referencia usa contexto de 4096 tokens (`-cs 4096`) |
| Tipos de cuantizacion | EXL3 de tasa mixta (formato de ExLlamaV3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `exllamav3`) |

## Arquitectura y entrenamiento

El borrador se deriva de Qwen/Qwen3.5-4B (relación `base_model_relation: drafter`) y adopta el mecanismo DFlash, nativo en ExLlamaV3 1.7.6 o superior. En cada paso propone hasta 7 tokens (`-ndt 7`) con muestreo top-k 1; el objetivo Qwen3.5-4B los comprueba en una única pasada y retiene los aceptados. La conversión a EXL3 de tasa mixta se realizó a partir de un borrador BF16 previo, reduciendo el pico de memoria GPU respecto a ese borrador.

No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. La aceptación del borrador se evaluó con una regla relativa, no con una prueba exacta: la longitud de aceptación media tau fue de 2,266 tokens por paso de verificación con el borrador EXL3 de tasa mixta, frente a 2,277 con el borrador BF16.

## Capacidades

- Aceleración de decodificación mediante decodificación especulativa con DFlash nativo en ExLlamaV3 1.7.6 o superior.
- Propuesta de hasta 7 tokens por paso de verificación (profundidad de borrador configurable).
- Ejecución conjunta con el objetivo EXL3 UnstableLlama/Qwen3.5-4B-exl3-4.00bpw en la rama `main`.
- Integración con el script `examples/chat.py` de ExLlamaV3 para chat de un solo turno y de múltiples turnos a través del modelo objetivo.
- El modelo objetivo Qwen3.5-4B aporta generación de texto y razonamiento; las capacidades propias de este repositorio se limitan a proponer tokens.
- Sin soporte declarado de tool calling, agentes, visión, audio ni modo de razonamiento específico en el borrador.

## Casos de uso

- Ejecución interactiva de un solo usuario en ExLlamaV3: el borrador se carga junto al objetivo EXL3 y eleva la tasa de decodificación voraz de 149,40 a 203,71 tok/s en una RTX 5090, mejorando la experiencia de chat local.
- Chat con contexto moderado en GPU de consumo: con el objetivo y el borrador coexistiendo en 3349,4 MiB de memoria pico, se puede atender una sesión individual de 4096 tokens en GPUs de 16 GB o más sin recurrir a decodificación simple.
- Educación y depuración de memoria GPU: el ejemplo incluido en la ficha de modelo lanza una pregunta sobre *memory coalescing* y *bank conflicts* por `examples/chat.py` con `-rs32`, útil como test de integración de la pila ExLlamaV3.
- Comparación de borradores en una misma instalación: el repositorio documenta el contraste frente al borrador BF16 (1,439x de tasa, menor pico de memoria), de modo que se puede evaluar la ganancia de la cuantización EXL3 en pipelines ya existentes.
- Despliegue de demostración en un servidor dedicado a una única sesión: al no estar optimizado para lotes, encaja en entornos de prototipado o demos donde un solo usuario consume toda la GPU y se prioriza la latencia por token.
- Validación de la regla de aceptación en producción: las métricas de coincidencia (129/160 filas voraces idénticas a la decodificación simple, 147/160 idénticas al brazo BF16) permiten fijar controles de calidad sobre la salida antes de integrar la aceleración en un flujo más amplio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en decodificación voraz sobre una NVIDIA GeForce RTX 5090, con 80 prompts de google/IFEval, profundidad de borrador 7 y hasta 128 tokens nuevos:

| Métrica | Valor |
|---|---|
| Tasa de decodificación con el borrador EXL3 de tasa mixta | 203,71 tok/s |
| Tasa de decodificación con el objetivo EXL3 sin borrador | 149,40 tok/s |
| Aceleración frente al objetivo EXL3 simple | 1,364x (IC 95% emparejado: [1,282; 1,450]) |
| Aceleración frente al borrador BF16 | 1,439x |
| Longitud de aceptación tau (borrador EXL3 de tasa mixta) | 2,266 tokens por paso de verificación |
| Longitud de aceptación tau (borrador BF16) | 2,277 tokens por paso de verificación |
| Filas voraces con los mismos token IDs que la decodificación simple | 129/160 (31 filas difirieron) |
| Filas voraces con los mismos token IDs que el brazo BF16 | 147/160 |
| Pico de memoria GPU asignada (objetivo, borrador y cachés) | 3349,4 MiB |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3349,4 MiB de memoria GPU asignada en el pico medido, que cubre el objetivo EXL3 UnstableLlama/Qwen3.5-4B-exl3-4.00bpw, el borrador y las cachés para la configuración de prueba; hay que reservar memoria adicional para el contexto propio del usuario.
- GPU recomendadas: NVIDIA GeForce RTX 5090 en la medición de referencia; no se han publicado resultados en A100, H100 ni RTX 4090.
- GPU de consumo: el pico de 3,3 GB deja holgura para GPUs de consumo con 16 GB o más, siempre que el contexto añadido no sobrepase el margen disponible; no hay datos publicados para tarjetas con menos VRAM.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash, usando `examples/chat.py` del checkout v1.7.6 y `requirements_examples.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento estimados: 203,71 tok/s de decodificación voraz en RTX 5090 con un solo prompt y un solo usuario, sin incluir prefill. No hay cifras de throughput con lotes; el autor advierte de que para servir a varios usuarios simultáneos la decodificación por lotes simple puede ser más rápida.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-DFlash-EXL3 (este repositorio) | Borrador de decodificación especulativa DFlash en EXL3 de tasa mixta | 165.218.304 (pesos del borrador) | No disponible; prueba con 4096 | 203,71 tok/s; 1,364x frente al objetivo simple; 1,439x frente al borrador BF16 | Apache 2.0 | Hugging Face, librería `exllamav3`, repo de 0,3 GB |
| Borrador BF16 de Qwen3.5-4B (del que proviene la conversión) | Borrador de decodificación especulativa en BF16 | No disponible | No disponible | 1,439x más lento que la versión EXL3; tau 2,277; mayor pico de memoria que el brazo EXL3 | No disponible en la información proporcionada | No se indica enlace |
| Qwen/Qwen3.5-4B | Modelo objetivo de generación de texto | 4B nominales | No disponible en la información proporcionada | No aplica como borrador | No disponible en la información proporcionada | Hugging Face |
| UnstableLlama/Qwen3.5-4B-exl3-4.00bpw | Objetivo de Qwen3.5-4B cuantizado en EXL3 a 4,00 bpw | No disponible | No disponible | Objetivo usado con y sin borrador; 149,40 tok/s sin borrador | No disponible en la información proporcionada | Hugging Face, rama `main` |

## Limitaciones y advertencias

- No es un modelo independiente: solo aporta utilidad emparejado con Qwen/Qwen3.5-4B y el objetivo EXL3 UnstableLlama/Qwen3.5-4B-exl3-4.00bpw (rama `main`), que debe descargarse aparte.
- Requiere ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash; la compilación concreta del objetivo no está probada, según indica el autor.
- La salida puede diferir de la decodificación simple del mismo objetivo: 129 de 160 filas voraces coincidieron con los mismos token IDs. La validación del objetivo se realizó bajo una regla relativa, no mediante una prueba de exactitud.
- La aceleración está pensada para un solo usuario a la vez; en servicio con peticiones concurrentes, la decodificación por lotes convencional puede resultar más eficiente.
- Los resultados declarados no están verificados por terceros (`verified: false` en el model-index) y se limitan a 80 prompts de IFEval en una única RTX 5090.
- El pico de 3349,4 MiB no incluye el contexto del usuario; en contextos largos hay que comprobar el margen de VRAM de la GPU.
- El borrador declara únicamente inglés; no hay información sobre sesgos, tasas de alucinación ni comportamiento multilingüe del componente auxiliar.
- Licencia Apache 2.0 en el borrador; no se documentan restricciones adicionales para uso comercial, pero los términos del objetivo y del modelo base deben revisarse por separado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash-EXL3
- Modelo base en el Hub: https://huggingface.co/Qwen/Qwen3.5-4B
- Objetivo EXL3 emparejado: https://huggingface.co/UnstableLlama/Qwen3.5-4B-exl3-4.00bpw/tree/main
- Fichero de datos de la release: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash-EXL3/resolve/main/oneiron-release.json
