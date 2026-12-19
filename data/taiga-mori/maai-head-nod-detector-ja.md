# Taiga-Mori/maai-head-nod-detector-ja

## Resumen
MaAI head-nod detector (Japanese) es un conjunto de dos modelos de deteccion de asentimientos de cabeza (head nods) a partir de video y voz, desarrollado por Taiga Mori en el marco del proyecto MaAI-NodDet (MaAI-Kyoto). El modelo resuelve un problema concreto de los sistemas de dialogo hablado: detectar de forma automatica y en tiempo real una senal no verbal clave que regula los turnos de palabra y la escucha activa. Incluye una variante causal (online) que decide cada 40 ms sin mirar al futuro y una variante offline que analiza ventanas de 60 s para anotacion.

La arquitectura combina caracteristicas de movimiento de cabeza a 25 Hz (rotacion, cinco landmarks faciales de MediaPipe y flujo optico denso con OpenCV DIS) con dos flujos de voz a 12,5 Hz codificados por el encoder congelado Mimi de Kyutai. Sobre esas representaciones se aplica un Conformer de 4 capas con dimension 128, con un total de unos 2,0 M de parametros sin contar el encoder Mimi. El modelo esta entrenado exclusivamente sobre conversaciones en japones y se publica bajo licencia MIT.

Su relevancia actual reside en que es un modelo pequeno (2 M de parametros), ejecutable en CPU a unos 18 ms por fotograma, y orientado a un caso de uso muy especifico pero poco cubierto: la deteccion multimodal de comportamiento no verbal para sistemas de dialogo y anotacion linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 4 capas (d = 128) sobre caracteristicas de movimiento de cabeza y voz codificada con Mimi |
| Parametros totales | Aproximadamente 2,0 M (sin el encoder Mimi) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Online: 8 s de pasado; offline: ventana completa de 60 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (voz); el modo solo video es independiente del idioma |
| Licencia | MIT (pesos); Mimi: CC BY 4.0; MediaPipe Face Landmarker: Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`) |

## Arquitectura y entrenamiento
El modelo procesa dos modalidades. La rama visual recibe a 25 Hz la rotacion de la cabeza, cinco landmarks faciales extraidos con MediaPipe Face Landmarker, la posicion de la cabeza ajustada a partir de ellos y flujo optico denso (OpenCV DIS) alrededor del rostro. La rama de voz, opcional, recibe a 12,5 Hz dos flujos: la voz del hablante y la de su interlocutor, cada uno codificado por el encoder congelado Mimi de Kyutai. Los fotogramas de cabeza atienden a ambos flujos de voz y se procesan con un Conformer de 4 capas y dimension 128.

La variante online es causal: solo atiende a los ultimos 8 s y emite una decision cada 40 ms sin lookahead. La variante offline atiende a una ventana completa de 60 s y esta pensada para anotacion. La salida es una probabilidad de asentimiento por fotograma a 25 Hz.

El entrenamiento se realizo sobre dos corpus en japones: un corpus propio de conversaciones informales de dos participantes (aun no publicado) y el Chiba University 3-party Conversation Corpus (Den y Enomoto, 2007). Los conjuntos de entrenamiento y test no comparten hablantes ni conversaciones, y la epoca se selecciono sobre los conjuntos de desarrollo de ambos corpus. No se indica en la informacion disponible si se empleo RLHF, DPO u otra tecnica de ajuste.

## Capacidades
- Deteccion de asentimientos de cabeza por fotograma a 25 Hz en conversaciones grabadas o en directo.
- Deteccion causal en tiempo real (online) con decision cada 40 ms y sin lookahead.
- Deteccion offline sobre ventanas de 60 s para anotacion de alta precision.
- Fusion multimodal de video y voz, con dos flujos de voz separados (hablante e interlocutor).
- Funcionamiento solo con video cuando no hay audio por canales separados o el idioma no es japones.
- Salida compatible con formatos de anotacion ELAN (`.eaf`) y CSV.
- Servicio HTTP local (`maai-noddet serve`) para integracion en sistemas de dialogo.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso
- Sistemas de dialogo hablado en tiempo real: el detector online permite que un agente conversacional reaccione a los asentimientos del usuario como senal de escucha activa y de cesion de turno, con una latencia de 40 ms por decision y unos 18 ms por fotograma en CPU.
- Anotacion linguistica de corpus: la variante offline genera archivos ELAN y CSV que pueden revisarse manualmente, reduciendo el coste de anotar asentimientos en grabaciones de conversaciones de hasta 60 s por ventana.
- Analisis de interaccion en investigacion: permite cuantificar la frecuencia, duracion y sincronia de asentimientos en estudios de conversacion, con F1 de eventos de 0,857 a 0,884 en el corpus propio en japones.
- Robots sociales y avatares: el detector puede alimentar la logica de turnos de un robot que debe detectar cuando el usuario asiente para continuar o ceder la palabra, ejecutandose en CPU sin GPU dedicada.
- Herramientas de accesibilidad y transcripcion enriquecida: anadir marcas de asentimiento a transcripciones de reuniones o entrevistas en japones para facilitar la revision posterior.
- Evaluacion de calidad de conversaciones: medir la proporcion de asentimientos del interlocutor en sesiones de atencion al cliente o entrevistas para analizar la dinamica de la interaccion.
- Integracion en pipelines de captura con microfonos individuales: en cabinas o estudios con un microfono por participante, la fusion video+voz mejora ligeramente el F1 respecto al modo solo video (0,863 frente a 0,857 en online).

## Benchmarks y rendimiento

Los resultados publicados son de F1 de eventos con umbral 0,5 sobre conversaciones de test no vistas, tras suavizar la salida por fotograma con voto por mayoria y considerar correcto un asentimiento detectado si solapa con uno anotado.

| Conjunto de test | Online, video | Online, video + voz | Offline, video | Offline, video + voz |
|---|---|---|---|---|
| Propio (japones, dos participantes) | 0,857 | 0,863 | 0,880 | 0,884 |
| Chiba (japones, tres participantes) | 0,729 | 0,734 | 0,757 | 0,759 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de proposito general.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con unos 2,0 M de parametros mas el encoder Mimi congelado, el modelo es muy ligero y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU de consumo: si, aunque no es necesario; cualquier GPU moderna puede ejecutarlo.
- Opciones de despliegue: paquete `maai-noddet` (`pip install maai-noddet`), con los comandos `maai-noddet annotate` (offline) y `maai-noddet serve` (online, servidor HTTP en `http://localhost:8765`); tambien puede usarse directamente con PyTorch cargando los state dicts.
- Latencia y throughput: aproximadamente 18 ms por fotograma en CPU de escritorio (Intel Core i5-14600, 4 hilos), incluyendo seguimiento facial y flujo optico.

## Comparativa con modelos similares
No se han encontrado en la informacion disponible modelos comparables de deteccion de asentimientos de cabeza con caracteristicas equivalentes (multimodal video+voz, causal y offline, licencia permisiva). La comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias
- Una sola persona por video, filmada aproximadamente de frente.
- Los canales de voz deben proceder de un microfono individual por participante; un microfono de sala que mezcla hablantes difiere de los datos de entrenamiento y obliga a usar solo video.
- Para idiomas distintos del japones, debe usarse solo la modalidad de video.
- Transferencia cultural limitada: los modelos se entrenaron con conversaciones en japones y la forma de asentir varia entre culturas y situaciones, por lo que conviene validar la salida con datos propios.
- Riesgo de falsos positivos y negativos en conversaciones de tres o mas participantes: el F1 baja de 0,857-0,884 (dos participantes) a 0,729-0,759 (tres participantes).
- La licencia MIT de los pesos no cubre las dependencias: el encoder Mimi es CC BY 4.0 y MediaPipe Face Landmarker es Apache-2.0, con sus propias obligaciones de atribucion.
- El corpus propio de dos participantes y el articulo de evaluacion estan marcados como "coming soon", por lo que la reproducibilidad completa del entrenamiento no esta disponible todavia.
- Es un modelo de proposito muy especifico: no sirve para generacion de texto ni tareas generales de IA.

## Enlaces
- Hugging Face: https://huggingface.co/Taiga-Mori/maai-head-nod-detector-ja
- Repositorio MaAI-NodDet: https://github.com/MaAI-Kyoto/MaAI-NodDet
- Encoder Mimi (Kyutai): https://huggingface.co/kyutai/mimi
- Chiba University 3-party Conversation Corpus (Den y Enomoto, 2007): https://doi.org/10.1002/9780470512470.ch17
- Mori et al. (2025), Structure of Nods in Conversation, PLOS ONE: https://doi.org/10.1371/journal.pone.0323448
