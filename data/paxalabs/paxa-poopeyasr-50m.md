# paxalabs/paxa-poopeyasr-50m

## Resumen

Paxa PoopeyASR-50M es un modelo de reconocimiento automático del habla (ASR) desarrollado por paxalabs, especializado en tailandés e inglés, con soporte explícito para code-switching entre ambos idiomas y para la variante regional isan. Con 50.531.787 parámetros, se posiciona como un modelo compacto orientado a inferencia en CPU y en dispositivos, lo que lo hace adecuado para transcripción en tiempo real y despliegues de bajo coste sin GPU dedicada.

El modelo aborda un problema concreto del ecosistema ASR: la escasez de modelos pequeños y precisos para tailandés que además manejen mezcla de idiomas y acentos regionales. Incorpora capacidades poco habituales en este rango de tamaño, como marcas de tiempo a nivel de palabra, refuerzo de palabras clave (hotwords) y transcripción en streaming, lo que amplía su utilidad más allá de la simple transcripción por lotes.

Su relevancia actual radica en la combinación de tamaño reducido, licencia CC BY-SA 4.0 y un conjunto de benchmarks declarados sobre el Thai ASR Leaderboard, FLEURS Thai, GigaSpeech 2 Thai e isan, entre otros. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo CTC; se menciona destilación de conocimiento en los tags) |
| Parámetros totales | 50.531.787 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de audio no especificada) |
| Tipos de cuantización | no disponible (se ofrecen pesos PyTorch, ONNX y safetensors) |
| Idiomas soportados | tailandés (th), inglés (en); incluye code-switching th-en e isan |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo CTC (Connectionist Temporal Classification) para ASR, con 50,5 millones de parámetros y pesos distribuidos en safetensors, ONNX y PyTorch. Los tags de la model card mencionan destilación de conocimiento como técnica de entrenamiento, lo que explicaría la relación entre su reducido tamaño y los resultados declarados. No se especifican en la información proporcionada el número de tokens de audio, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino supervisado adicionales más allá de la destilación.

El modelo incluye soporte declarado para marcas de tiempo a nivel de palabra, refuerzo de palabras clave (hotwords) y decodificación en streaming, capacidades que condicionan el diseño de inferencia aunque no se detalla su implementación interna. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de eficiencia más allá de la orientación general a CPU y dispositivos.

## Capacidades

- Reconocimiento automático del habla en tailandés e inglés, con manejo de code-switching tailandés-inglés en una misma emisión.
- Transcripción de la variante regional isan.
- Generación de marcas de tiempo a nivel de palabra.
- Refuerzo de palabras clave (hotwords) para sesgar la decodificación hacia términos concretos.
- Transcripción en streaming y en tiempo real.
- Generación de subtítulos.
- Inferencia en CPU y en dispositivos (on-device).
- Exportación a ONNX para despliegue en entornos sin PyTorch.

## Casos de uso

- Subtitulado automático de vídeo y audio en tailandés: el modelo genera marcas de tiempo por palabra, lo que permite alinear subtítulos con precisión sin un paso posterior de forced alignment.
- Transcripción en tiempo real de reuniones y llamadas: el modo streaming y la orientación a CPU permiten desplegarlo en servidores modestos o en el propio dispositivo del usuario, reduciendo latencia y coste.
- Atención al cliente con mezcla de idiomas: el soporte de code-switching th-en cubre conversaciones donde el hablante alterna tailandés e inglés, frecuentes en entornos corporativos y turísticos.
- Indexación y búsqueda de archivos de audio: la transcripción por lotes con marcas de tiempo facilita la creación de índices buscables sobre grabaciones largas.
- Aplicaciones móviles y de borde: con 50 millones de parámetros y exportación ONNX, puede integrarse en apps que requieran transcripción local sin conexión.
- Sesgo léxico en dominios específicos: el refuerzo de hotwords permite mejorar la precisión sobre nombres propios, terminología médica o jerga sectorial sin reentrenar el modelo.
- Documentación de contenido en isan: cubre una variante regional habitualmente desatendida por los modelos ASR generalistas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Thai ASR Leaderboard (clips completos) | CER ponderado (índice) | 13,33 |
| Thai ASR Leaderboard (streaming) | CER ponderado (índice) | 13,84 |
| FLEURS Thai | CER | 7,27 |
| Isan | CER | 5,49 |
| TVSpeech | CER | 5,28 |
| GigaSpeech 2 Thai | CER | 10,29 |
| Reuniones, micrófono cercano | CER | 16,58 |
| Reuniones, micrófono lejano | CER | 45,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa dado el tamaño de 50,5 millones de parámetros; el repo completo ocupa 0,9 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente si se desea acelerar.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, y previsiblemente llama.cpp u Ollama no aplican por tratarse de un modelo de audio; sí es habitual desplegarlo con servidores de inferencia ASR basados en ONNX o con wrappers de PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor declara soporte de streaming y tiempo real, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (ASR tailandés de tamaño reducido). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en todos los casos).
- El rendimiento con micrófono lejano es notablemente peor (CER 45,45) que con micrófono cercano (16,58), lo que limita su uso en salas sin micrófonos adecuados.
- El alcance lingüístico se limita a tailandés, inglés, code-switching th-en e isan; no se declara soporte para otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible; en ASR, los errores se manifiestan como sustituciones, omisiones e inserciones, especialmente en audio ruidoso o con acentos no representados.
- La ventana de audio y el comportamiento con emisiones muy largas no están especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper de referencia (arXiv): https://arxiv.org/abs/2612.05198
