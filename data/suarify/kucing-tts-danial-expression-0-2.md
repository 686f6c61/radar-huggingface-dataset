# Suarify/kucing-tts-danial-expression-0.2

## Resumen

Kucing TTS — Danial Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido en formato ONNX con un peso de 8,46 MB. Se trata de un modelo independiente de la familia Kucing TTS que incorpora etiquetas de expresión emocional insertadas en el texto de entrada para modular la prosodia (F0, velocidad y energía) antes del vocoder, además de etiquetas de evento que insertan clips cortos con la voz del hablante Danial.

El modelo resuelve un problema concreto: la generación de habla expresiva en malayo con control explícito de la emoción mediante marcadores textuales, algo poco habitual en modelos TTS de tamaño reducido y licencia permisiva. Su reducido tamaño y su exportación a ONNX lo hacen apto para despliegue en entornos con recursos limitados, incluidos navegadores mediante WebGPU, según indica la propia model card.

La versión 0.2 no modifica los pesos respecto a 0.1: los cambios se limitan a un grafo seguro para WebGPU (eliminación de operaciones en float64 y acotado de índices int64 en operaciones slice). La relevancia actual reside en su combinación de licencia Apache-2.0, tamaño mínimo y soporte de etiquetas de emoción en un idioma con cobertura limitada en el ecosistema TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con etapa de vocoder; familia Kucing TTS, backend StyleTTS 2 segun tag `style_text_to_speech_2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo distribuido ya cuantizado (`onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio (`style_text_to_speech_2`), que apuntan a un diseno del tipo StyleTTS 2: un modelo de sintesis con control de estilo que modifica parametros prosodicos (F0, velocidad y energia) antes de la etapa de vocoder. El pipeline declarado es `style_text_to_speech_2`, lo que es coherente con el mecanismo de etiquetas de estilo descrito en la model card.

No se han publicado datos sobre el numero de parametros, el volumen o la composicion del corpus de entrenamiento, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables de forma habitual en TTS, pero no confirmado). La innovacion destacable es el control de emociones mediante etiquetas textuales en linea (`[sedih]`, `[gembira]`, etc.) y la insercion de eventos vocales pregrabados o generados (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`). La version 0.2 incorpora un grafo compatible con WebGPU: sin operaciones float64 y con limites de slice int64 acotados; los pesos no cambian respecto a 0.1.

## Capacidades

- Sintesis de voz en malayo a partir de texto.
- Control de emociones mediante etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Insercion de eventos vocales: `[ketawa]` (risa), `[hela]` (respiracion/suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Modulacion de F0, velocidad y energia antes del vocoder segun la etiqueta de estilo.
- Inferencia mediante ONNX, con grafo compatible con WebGPU.
- Uso mediante la libreria `kucing` (clase `Kucing`).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- **Audiolibros y narracion en malayo**: el modelo permite alternar estilos como `[tenang]` o `[sedih]` entre fragmentos para dar matices narrativos sin reentrenar ni cambiar de hablante.
- **Asistentes de voz para dispositivos de bajos recursos**: con 8,46 MB en ONNX cuantizado, puede integrarse en aplicaciones moviles o embebidas que necesiten TTS en malayo sin depender de la nube.
- **Prototipado web con WebGPU**: el grafo de la version 0.2 esta adaptado para ejecutarse en navegador, lo que facilita demos interactivas de TTS expresivo sin backend.
- **Contenido para redes sociales y doblaje corto**: las etiquetas de evento (`[ketawa]`, `[terkejut]`) permiten generar clips con reacciones expresivas para videos breves.
- **Accesibilidad**: lectura en voz alta de textos en malayo con enfasis emocional para usuarios con discapacidad visual o dificultades de lectura.
- **Investigacion en TTS expresivo de bajo coste**: sirve como linea base reproducible (licencia Apache-2.0, pesos ONNX) para experimentos de control prosodico en lenguas de bajos recursos.
- **Videojuegos y NPCs**: generacion de lineas de dialogo con emociones predefinidas en tiempo de ejecucion, dado el reducido coste computacional del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que la inferencia cabe en cualquier GPU con unos pocos cientos de MB libres (no se dispone de cifra exacta de memoria en tiempo de ejecucion).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente. Tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), ejecucion en navegador via WebGPU y la libreria `kucing` del autor. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparacion se limita a aspectros verificables de disponibilidad y licencia.

| Modelo | Idioma | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Kucing TTS Danial Expression 0.2 | Malayo | ONNX | 8,46 MB | Apache-2.0 | Etiquetas de emocion y eventos; WebGPU |
| Otros modelos TTS multilingues (p. ej. Piper, Coqui) | Multiples | ONNX / otros | Variable | Variable | No se dispone de datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (malayo); no se garantiza un comportamiento correcto con texto en otros idiomas.
- Un solo hablante (Danial); no se documenta clonacion de voz ni multi-hablante.
- El control emocional depende de etiquetas explicitas; textos sin etiquetas pueden sonar neutros o inconsistentes.
- Riesgo de prosodia incorrecta o artefactos en frases largas o con puntuacion atipica; no se han publicado evaluaciones objetivas (MOS, WER) que lo cuantifiquen.
- Tamano de repo de 0,0 GB en la ficha de Hugging Face, aunque la model card declara 8,46 MB para el ONNX; conviene verificar la integridad de los archivos antes de desplegar.
- La model card se titula "Danial Expression 0.1" mientras que el ID del repositorio es 0.2; la version 0.2 solo cambia el grafo (compatibilidad WebGPU), no los pesos.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales, pero debe conservarse el aviso de licencia.
- No se documentan sesgos especificos; al ser un modelo de un solo hablante y un solo idioma, puede reflejar las caracteristicas del corpus de entrenamiento, no publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-expression-0.2
- No se han encontrado en la informacion proporcionada otros enlaces (paper, blog, repositorio o demo) adicionales.
