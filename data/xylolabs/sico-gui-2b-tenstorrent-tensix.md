# Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix

## Resumen
Sico-GUI-2B es un modelo de visión-lenguaje (VLM) de 2B parámetros orientado a la actuación sobre interfaces gráficas de Android. Lo desarrolla Microsoft Sico y está diseñado para operar como agente de GUI: observa capturas de pantalla del teléfono y emite acciones estructuradas (toque, escritura, desplazamiento, navegación, respuesta) para completar tareas de extremo a extremo. Deriva de Qwen3.5-2B y se afina mediante siete rondas de co-evolución de datos y modelo, un enfoque de bucle cerrado en el que las propias interacciones del modelo generan los datos de la iteración siguiente. La familia incluye variantes de 0.8B, 2B, 4B y 9B.

Esta ficha corresponde a la variante promovida por Xylolabs para aceleradores Tenstorrent Tensix (Blackhole), cuantizada en coma flotante de bloque (BFP) en dos formatos: `bfp8/` y `bfp4/`. Cubre tanto el codificador visual como el modelo de lenguaje, mientras que embeddings, normalizaciones, convoluciones y la cabeza de salida permanecen en BF16. La relevancia práctica está en que permite ejecutar un VLM de 2B sobre hardware Tenstorrent en lugar de GPU NVIDIA, con cifras medidas de rendimiento, consumo y energía, y con una licencia MIT heredada del modelo base.

Arquitectura multimodal de visualización y lenguaje basada en Qwen3.5 según el tag del repositorio; el tamaño de contexto y la composición exacta de parámetros activos no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language (tag `qwen3_5`), derivada de Qwen3.5-2B; codificador visual y modelo de lenguaje cuantizados en BFP |
| Parametros totales | 2B (según la nomenclatura del modelo base y de la familia Sico-GUI) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible en la ficha general; en los benchmarks se emplea `max_seq=4224` |
| Tipos de cuantizacion | BFP8 y BFP4 (block floating point para Tensix); embeddings, norms, convoluciones y output head en BF16 |
| Idiomas soportados | No disponible (los benchmarks de KL cubren inglés, coreano, chat y código, pero no es una declaración de idiomas soportados) |
| Licencia | MIT |
| Formato de pesos | safetensors; carpetas `bfp8/` y `bfp4/` para Tenstorrent Tensix, almacenadas en BF16 |

## Arquitectura y entrenamiento
El modelo base microsoft/Sico-GUI-2B es un VLM multimodal que combina un codificador de imágenes con un modelo de lenguaje Qwen3.5-2B. Se ha afinado sobre siete rondas sucesivas de co-evolución datos-modelo (el método central del proyecto Sico): las trayectorias de interacción del agente forman el conjunto de entrenamiento de la siguiente iteración, de modo que datos y modelo se refinan mutuamente en el dominio GUI. La salida se estructura como acciones discretas de interfaz (tap, type, scroll, navigate, answer).

La variante de Xylolabs aplica cuantización BFP en formato GPTQ-like para las unidades Tensix de Tenstorrent, con pesos en BF16 fuera de las matrices cuantizadas. Según la model card, `bfp8/` presenta un KL medio frente a BF16 de 0.0018 y un top-1 del 97.9 %, mientras que `bfp4/` eleva el KL a 0.0987 y reduce el top-1 al 85.9 %; la evaluación cubre el modelo de lenguaje sobre 39.015 posiciones en texto inglés, coreano, chat y código. Ambos directorios ocupan 4,427 GB porque almacenan BF16. El autor reporta paridad 32/32 en decodificación greedy con el runner, con un PCC mínimo por capa de entre 0.999962 y 0.999980.

## Capacidades
- Comprensión de capturas de pantalla de Android y emisión de acciones estructuradas (tap, type, scroll, navigate, answer).
- Ejecución de tareas de extremo a extremo como agente de GUI, incluyendo razonamiento multi-paso para localizar controles y navegar menús.
- Generación y diálogo de texto en el modelo de lenguaje subyacente (la evaluación de KL incluye text, chat y código).
- Capacidades multilingües parciales verificadas en inglés y coreano en la evaluación de cuantización; no consta una lista oficial de idiomas.
- Procesamiento de texto e imagen en combinación (pipeline `image-text-to-text`).
- Ejecución sobre hardware Tenstorrent Blackhole mediante `tensix-runner` con kernels propios, con soporte de trazado y de paralelismo de tensor (TP2/TP4, `FABRIC_1D_RING`).
- Decodificación especulativa desactivada en las mediciones publicadas (MTP off).

## Casos de uso
- Automatización de pruebas de aplicaciones Android: el modelo recibe capturas de pantalla de un emulador y emite toques y escrituras para recorrer flujos de UI, sustituyendo scripts de coordenadas rígidos por un agente que interpreta el estado visual. La inferencia sobre Blackhole a 164-247 tok/s en `bfp4/` permite iteraciones rápidas en bucle de prueba.
- Agentes de asistencia móvil en el dispositivo: en un despliegue embebido con Tenstorrent, el VLM interpreta la pantalla del usuario y propone la siguiente acción, con consumo de 65,8 W por chip (0,356 J/tok en 1 chip `bfp4/`), adecuado para equipos con presupuesto térmico y eléctrico acotado.
- Rellenado de formularios y extracción de datos en aplicaciones móviles: la secuencia tap-type-answer permite completar formularios a partir de una especificación de tarea y de la pantalla actual, útil en prospección o atención a clientes parcialmente automatizada.
- Bots de atención a usuarios de aplicaciones móviles: guiado paso a paso con capturas en cada turno, donde el contexto de hasta 4224 posiciones cubre secuencias de varios paneles y diálogos en pantalla.
- Evaluación comparativa de cuantización en silicio no NVIDIA: servir como carga realista de VLM para medir KL, top-1 y paridad frente a BF16 en Blackhole, y para contrastar `bfp4/` frente a `bfp8/` en latencia, throughput y energía.
- Investigación en co-evolución datos-modelo: usar el agente desplegado para generar nuevas trayectorias en dominio GUI que alimenten la siguiente iteración de entrenamiento, el bucle que motivó la familia Sico-GUI.
- Validación de accesibilidad y navegación en interfaces: el agente puede comprobar que botones y flujos son alcanzables mediante instrucciones en lenguaje natural, ejecutando la tarea y registrando acciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente métricas de fidelidad de cuantización y de inferencia sobre Blackhole.

Fidelidad de cuantización frente a BF16 (modelo de lenguaje, 39.015 posiciones en inglés, coreano, chat y código):

| Carpeta | Tamano (GB) | KL medio a BF16 | Top-1 (%) |
|---|---:|---:|---:|
| `bfp8/` | 4,427 | 0,0018 | 97,9 |
| `bfp4/` | 4,427 | 0,0987 | 85,9 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de serie, batch 1, decodificación trazada de texto, MTP desactivado, `max_seq=4224`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4/` | 1 | 5.928,38 | 164,61 | 158,74 | 185,06 | 65,8 | 0,356 | 32/32 greedy (PCC min por capa 0,999980) |
| `bfp4/` | 2 | 8.362,56 | 186,74 | 183,27 | 205,44 | 104,2 | 0,507 | 32/32 greedy (PCC min 0,999979) |
| `bfp4/` | 4 | 7.806,07 | 247,49 | 239,12 | 276,28 | 192,7 | 0,697 | 32/32 greedy (PCC min 0,999975) |
| `bfp8/` | 1 | 6.493,17 | 102,71 | 101,59 | 110,24 | 63,0 | 0,571 | 32/32 greedy (PCC min 0,999979) |
| `bfp8/` | 2 | 6.554,42 | 136,80 | 133,25 | 155,33 | 111,3 | 0,716 | 32/32 greedy (PCC min 0,999962) |
| `bfp8/` | 4 | 8.253,00 | 205,54 | 197,03 | 217,64 | 200,6 | 0,922 | 32/32 greedy (PCC min 0,999978) |

Observación: en `bfp4/` el throughput crece al pasar de 1 a 4 chips, pero la potencia medida sube de 65,8 W a 192,7 W y la eficiencia energética empeora (de 0,356 a 0,697 J/tok). La caída de top-1 en `bfp4/` (85,9 %) es un compromiso relevante frente al 97,9 % de `bfp8/`.

## Requisitos de hardware
- VRAM: no aplica en el sentido habitual; el destino principal es Tenstorrent Blackhole. El repositorio ocupa 8,9 GB totales, con cada carpeta de pesos (`bfp4/` o `bfp8/`) en 4,427 GB almacenados en BF16; ambas caben con holgura en 8 GB.
- GPU recomendadas: no se documentan cifras para GPU NVIDIA, AMD o Apple en la información disponible.
- Encaje en GPU de consumo: no disponible; el despliegue publicado se basa en Blackhole (TT-QuietBox 2) con 1, 2 o 4 chips p300c de 180 W TDP.
- Opciones de despliegue: Tenstorrent Blackhole mediante `tensix-runner` (v0.4.0 o superior, indicado en el prompt de inicio rápido) y `tensix-kernels`; soporte TP2 y TP4 con topología `FABRIC_1D_RING`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: con `bfp4/` y 1 chip, 164,61 tok/s en generación (tg128, d0) y 5.928,38 tok/s en prefill (pp512); con 4 chips, 247,49 tok/s en generación y 276,28 tok/s en tg512 sostenido. Con `bfp8/` y 1 chip, 102,71 tok/s en tg128 d0 y 6.493,17 tok/s en pp512. La primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B (Tenstorrent, esta ficha) | 2B | No disponible (4224 en pruebas) | VLM agente GUI Android sobre Tenstorrent | MIT | Hugging Face, Xylolabs |
| microsoft/Sico-GUI-2B (BF16) | 2B | No disponible | VLM agente GUI Android, referencia BF16 | MIT | Hugging Face, Microsoft |
| Sico-GUI-0.8B / 4B / 9B | 0,8B / 4B / 9B | No disponible | Misma familia, distintos tamaños | MIT | Hugging Face, Microsoft |
| Qwen3.5-2B | 2B | No disponible | Modelo base de lenguaje/visión del que deriva | No disponible | No disponible |

No hay datos de benchmarks de tareas para comparar precisión frente a otras alternativas; los únicos datos cuantitativos son las métricas de KL, top-1 y rendimiento en Blackhole frente a la versión BF16 del propio modelo.

## Limitaciones y advertencias
- Riesgo de alucinación de acciones: al ser un agente GUI, puede emitir toques o selecciones sobre elementos inexistentes o equivocados; conviene validar la acción antes de aplicarla en producción.
- La cuantización `bfp4/` degrada la fidelidad: top-1 del 85,9 % frente al 97,9 % de `bfp8/`. Para tareas sensibles, `bfp8/` es la opción recomendada por el propio autor.
- Idiomas: no hay lista oficial de idiomas soportados; la evaluación de cuantización usa inglés y coreano, pero no es una garantía de cobertura multilingüe.
- Contexto: no se publica la longitud de contexto oficial; las mediciones usan `max_seq=4224`, lo que acota las trayectorias largas de varios paneles.
- Restricciones de licencia: la licencia es MIT según el repositorio, pero puede haber términos adicionales del modelo base de Microsoft y de los componentes de terceros; conviene revisar la model card del modelo base antes de uso comercial.
- Dependencia de hardware: la variante está pensada para Tenstorrent Tensix; el rendimiento en GPU o CPU no está documentado y el flujo requiere compilar kernels propios (`tensix-runner`, `tensix-kernels`).
- Decodificación especulativa (MTP) desactivada en las mediciones publicadas, de modo que las cifras de throughput no representan el máximo alcanzable con todas las optimizaciones activas.
- La model card del proyecto indica que se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: el soporte comunitario y la validación independiente son escasos.

## Enlaces
- Hugging Face de la variante: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-2b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Proyecto Sico (GitHub): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness de código Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research (agentic evolution): https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
