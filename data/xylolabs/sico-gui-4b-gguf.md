# Xylolabs/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la versión cuantizada en formato GGUF de Sico-GUI-4B, un agente multimodal de interfaz gráfica para Android desarrollado por Microsoft dentro del proyecto Sico. El modelo observa la pantalla del teléfono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo, emitiendo un bloque de razonamiento seguido de una llamada a herramienta con la acción en JSON etiquetado en XML.

El modelo base tiene 4.000 millones de parámetros (4.205.751.296 según los metadatos del Hub), una longitud de contexto de 262.144 tokens y se ha obtenido por ajuste fino de Qwen3.5-4B a lo largo de siete rondas de co-evolución datos-modelo. La versión GGUF, publicada por Xylolabs, permite ejecutar el modelo en llama.cpp con soporte de proyector multimodal (`mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`) y cuantizaciones desde IQ2_M (1,58 GB) hasta Q8_0 (4,48 GB).

Su relevancia práctica reside en que traslada un agente GUI de 4B a hardware de consumo: con la cuantización Q4_K_M (2,73 GB) la inferencia cabe en GPU consumer y mantiene un 92,21 % de acuerdo top-1 con el modelo en BF16 según las mediciones del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto), ajustado desde Qwen3.5-4B |
| Parámetros totales | 4,21 mil millones (metadatos del Hub: 4.205.751.296) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantización | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; cuantizado con OBS/GPTQ e imatrix; proyectores mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Sico-GUI-4B es un modelo de lenguaje decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos. Genera como salida un bloque de razonamiento y resumen del paso, seguido de una única llamada a herramienta con la acción en JSON etiquetado en XML. Está ajustado a partir de Qwen3.5-4B, con un contexto declarado de 262.144 tokens.

El entrenamiento se realizó entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 días en total repartidos en siete rondas. La innovación metodológica es la co-evolución datos-modelo: las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento, que a su vez refina el modelo, en un bucle cerrado aplicado al dominio GUI. La versión GGUF no altera la arquitectura: Xylolabs convierte y cuantiza los pesos del modelo base con OBS/GPTQ, incluyendo archivos de proyector multimodal separados para llama.cpp.

## Capacidades

- Generación de texto con razonamiento explícito en un bloque previo a la acción.
- Comprensión de imágenes: interpreta capturas de pantalla de interfaz Android.
- Agente GUI de un solo paso por turno: emite una llamada a herramienta con acción JSON etiquetada en XML (tap, type, scroll, navigate, answer).
- Ejecución de tareas de extremo a extremo mediante múltiples pasos guiados por resúmenes de pasos anteriores.
- Soporte de tool calling / function calling en formato JSON etiquetado en XML.
- Capacidad conversacional y de respuesta a preguntas sobre el estado de la pantalla.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio o visión más allá de capturas de pantalla: no disponibles.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo recibe la captura de cada pantalla y emite la acción siguiente, integrándose en un arnés que ejecuta el gesto y devuelve la nueva captura, con el contexto de 262.144 tokens permitiendo mantener el historial de pasos de una prueba larga.
- Asistente de accesibilidad en dispositivo: el modelo interpreta la pantalla y genera la acción concreta (pulsar, escribir, desplazar) para usuarios con dificultades motoras, desplegado en local con la cuantización Q4_K_M de 2,73 GB.
- Agente de compras o formularios: tareas como rellenar campos, navegar entre pantallas y responder preguntas, aprovechando la salida estructurada en JSON para que el arnés valide cada acción antes de ejecutarla.
- Extracción de información de interfaz: el agente puede usar la acción `answer` para devolver datos leídos de la pantalla, útil en flujos de digitalización de documentos o tickets mostrados en el móvil.
- Prototipado y evaluación de agentes GUI en investigación: el formato GGUF y las cuantizaciones de menor tamaño (IQ2_M de 1,58 GB) permiten iterar sobre el arnés de eval en GPU consumer sin depender de infraestructura de servidor.
- Despliegue embebido en pipelines de automatización de dispositivo: llama-server expone una API compatible con endpoints y con `--jinja`, de modo que un orquestador externo puede encadenar captura → inferencia → ejecución de acción.
- Investigación en co-evolución datos-modelo: replicar el bucle de mejora con interacciones propias del usuario sobre el modelo de 4B como punto de partida.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de las cuantizaciones frente al modelo en BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto retenido. No se han publicado resultados de benchmarks de tareas GUI (tipo MMLU, HumanEval o tasas de éxito en tareas Android) en la información disponible.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 1,58 GB | 0,323347 | 72,92 % | 0,326866 | 0,302638 | 75,40 % | 5/7 |
| IQ3_XXS | 1,90 GB | 0,147295 | 81,84 % | 0,162959 | 0,136951 | 83,37 % | 7/7 |
| IQ3_XS | 1,97 GB | 0,132618 | 82,78 % | 0,146472 | 0,121225 | 84,30 % | 6/7 |
| Q3_K_M | 2,07 GB | 0,102208 | 84,76 % | 0,114052 | 0,097359 | 85,22 % | 6/7 |
| IQ3_M | 2,26 GB | 0,082597 | 86,00 % | 0,097127 | 0,075497 | 86,96 % | 6/7 |
| IQ4_XS | 2,43 GB | 0,036981 | 90,90 % | 0,047838 | 0,034470 | 91,13 % | 6/7 |
| IQ4_NL | 2,71 GB | 0,031695 | 91,78 % | 0,036927 | 0,026775 | 92,22 % | 6/7 |
| Q4_K_M | 2,73 GB | 0,027114 | 92,21 % | 0,032966 | 0,023646 | 92,85 % | 6/7 |
| Q5_K_M | 3,28 GB | 0,007478 | 95,94 % | 0,014745 | 0,006645 | 96,08 % | 6/7 |
| Q6_K | 3,68 GB | 0,003774 | 97,18 % | 0,006540 | 0,002962 | 97,12 % | 6/7 |
| Q8_0 | 4,48 GB | 0,001720 | 98,13 % | 0,004830 | 0,001417 | 98,23 % | 6/7 |

## Requisitos de hardware

- VRAM estimada para pesos: 1,58 GB (IQ2_M) a 4,48 GB (Q8_0). Hay que añadir el proyector multimodal (`mmproj-Q8_0.gguf` o `mmproj-BF16.gguf`) y la caché KV, cuyo tamaño a 262.144 tokens de contexto puede superar ampliamente el de los pesos en configuraciones largas.
- GPU recomendadas para producción: NVIDIA H200 (empleada por el autor para las mediciones) o cualquier GPU con al menos la VRAM de la cuantización elegida más el margen de caché KV.
- GPU consumer: sí cabe. Con Q4_K_M (2,73 GB) es viable en RTX 4090, RTX 3090 y GPUs de 8 GB o más para contextos moderados; IQ2_M e IQ3_XXS permiten incluso GPUs de 4-6 GB si se acorta el contexto.
- Despliegue: llama.cpp mediante `llama-server -hf Xylolabs/Sico-GUI-4B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`. El repo está etiquetado como `endpoints_compatible`, lo que indica compatibilidad con APIs de endpoints. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-GGUF | 4,21 B | 262.144 tokens | GGUF, 11 cuantizaciones | MIT | Cuantización de Microsoft Sico-GUI-4B |
| microsoft/Sico-GUI-4B | 4 B | 262.144 tokens | Pesos originales (GPTQ/BF16) | MIT | Modelo base, agente GUI Android, requiere más VRAM |
| microsoft/Sico-GUI-0.8B | 0,8 B | no disponible | no disponible | MIT | Misma familia, menor tamaño y precisión esperada |
| microsoft/Sico-GUI-9B | 9 B | no disponible | no disponible | MIT | Misma familia, mayor tamaño y precisión esperada |

No hay datos de rendimiento de tareas GUI para comparar entre los miembros de la familia en la información disponible.

## Limitaciones y advertencias

- Ámbito restringido a Android: el modelo está entrenado para GUI de Android; no hay evidencia de generalización a escritorio, iOS o web.
- Un solo paso por turno: cada salida contiene una única llamada a herramienta, por lo que se necesita un arnés externo que ejecute la acción y devuelva la nueva captura.
- Riesgo de alucinación en acciones: al predecir acciones JSON sobre una pantalla, una coordenada o un elemento mal identificado puede traducirse en una acción incorrecta; conviene validar cada acción antes de ejecutarla.
- Degradación con cuantizaciones agresivas: IQ2_M baja al 72,92 % de acuerdo top-1 en WikiText-2; para producción se recomienda Q4_K_M o superior.
- Coste de contexto: el contexto declarado de 262.144 tokens es del modelo base; con cuantizaciones pequeñas y ventanas muy largas la memoria de la caché KV puede dominar los requisitos de VRAM.
- Idiomas soportados no especificados: la model card no detalla cobertura lingüística; no se asume multilingüismo verificado.
- Licencia MIT: permite uso comercial y modificación, pero no se detallan otros avisos o condiciones adicionales en la información disponible.
- Sin benchmarks de éxito en tareas GUI publicados en la información disponible: no es posible afirmar tasas de finalización de tareas.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Arnés de evaluación: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Publicación de Microsoft Research sobre co-evolución: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmarks completos de la cuantización: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF/blob/main/BENCHMARKS.md
- Modelo base en el Hub citado por el autor: https://huggingface.co/Qwen/Qwen3.5-4B
