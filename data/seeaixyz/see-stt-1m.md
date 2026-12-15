# Seeaixyz/see-stt-1m

## Resumen

See-stt 1M es un modelo de reconocimiento automático del habla (ASR) desarrollado por See AI (fundador: Mahmoud Saad) especializado en árabe egipcio, concretamente en discurso de atención al cliente. Con 958.103 parámetros y un único archivo de pesos de 3,7 MB, está diseñado para ejecutarse en CPU en tiempo real o más rápido, lo que lo convierte en una opción de despliegue extremadamente ligera para entornos con recursos limitados.

El modelo parte de AuroraASR-1M (Apache 2.0, de AuroraAI-Research) y se entrenó con aproximadamente 200 horas de diálogo de atención al cliente en árabe egipcio (73.137 turnos alineados), seguido de una fase con árabe más general (Common Voice 18 Arabic y FLEURS ar_eg). Es un modelo experimental: su precisión medida en el dominio específico es de 44,68 % WER y 23,16 % CER, y el propio autor advierte que el rendimiento en árabe general o estándar (MSA) es mucho menor.

Su relevancia radica en su tamaño mínimo y su enfoque vertical: demuestra que es posible entrenar un ASR específico de dominio en CPU mediante un bucle de entrenamiento con recompensas por niveles de error, sin necesidad de infraestructura de GPU para la fase principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-style (stem convolucional stride 4 + 4 bloques Conformer, d=128, 4 cabezas de atencion, RoPE, conv depthwise kernel 15, FFN 384) + cabeza CTC |
| Parametros totales | 958.103 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: espectrograma log-mel de 80 bandas, audio mono 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en un unico archivo .pt de 3,7 MB) |
| Idiomas soportados | arabe (ar), especializado en arabe egipcio |
| Licencia | proprietary-see-ai (propietaria de See AI; redistribucion y uso comercial requieren permiso escrito) |
| Formato de pesos | PyTorch (.pt, archivo unico see-stt-1m.pt de 3,7 MB) |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo Conformer compacto: un stem convolucional con stride 4 seguido de 4 bloques Conformer de dimension 128, 4 cabezas de atencion con RoPE (rotary position embeddings), convolucion depthwise con kernel 15 y FFN de 384. La salida es una cabeza CTC sobre un vocabulario de 327 tokens que combina piezas BPE en ingles, caracteres arabes, digitos y puntuacion, de modo que los numeros se transcriben como digitos.

El entrenamiento partio de AuroraASR-1M (Apache 2.0) y uso aproximadamente 200 horas de dialogo de atencion al cliente en arabe egipcio (73.137 turnos alineados), mas una fase con arabe mas general (Common Voice 18 Arabic y FLEURS ar_eg). El entrenamiento inicial se hizo en GPU de Colab; la fase larga de "dimensional training" se ejecuto integramente en CPU: el modelo transcribe a ciegas, un profesor juzga la respuesta exacta y aplica recompensa o castigo segun el nivel de error (recompensa con CER ≤7 %, ligera con ≤15 %, media con ≤30 %, fuerte con >30 %), mostrando siempre la respuesta correcta. El mejor checkpoint se conserva por separado.

## Capacidades

- Transcripcion de voz a texto (ASR) en arabe egipcio, orientada a discurso de atencion al cliente.
- Procesamiento de audio mono a 16 kHz con espectrograma log-mel de 80 bandas.
- Salida CTC con 327 tokens: caracteres arabes, piezas BPE en ingles, digitos y puntuacion (numeros escritos como digitos).
- Ejecucion en CPU en tiempo real o mas rapido gracias a su tamano inferior a 1 millon de parametros.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo thinking.
- No soporta vision ni audio mas alla del ASR.
- Capacidad multilingue limitada: solo arabe (con foco en egipcio); el rendimiento en MSA es mucho menor segun el autor.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en arabe egipcio: el modelo esta entrenado especificamente con 200 horas de dialogo de este dominio, por lo que es adecuado para transcribir conversaciones de soporte telefónico en CPU sin GPU.
- Despliegue en dispositivos embebidos o entornos sin GPU: con 958.103 parametros y 3,7 MB de pesos, cabe en microcontroladores con PyTorch o en servidores modestos, permitiendo ASR en tiempo real en local.
- Prototipado rapido de pipelines de ASR en arabe egipcio: la API de dos funciones (`load_model` y `transcribe`) permite integrar el modelo en scripts de Python con `torch` y `numpy` en pocas lineas.
- Filtrado y enrutamiento de llamadas: la transcripcion de turnos cortos de atencion al cliente puede alimentar clasificadores posteriores para enrutar solicitudes (facturacion, soporte tecnico) en centros de llamadas egipcios.
- Generacion de subtitulos o notas para contenido de audio egipcio de dominio acotado: util cuando el vocabulario y el registro coinciden con el dominio de entrenamiento (servicio al cliente).
- Investigacion sobre entrenamiento eficiente en CPU: el bucle de recompensa/castigo por niveles de error documentado en `train.py` sirve como referencia para experimentos de ajuste fino con pocos recursos.
- Base para fine-tuning posterior en otros dominios del arabe egipcio: al partir de AuroraASR-1M y estar disponible el script de entrenamiento, puede adaptarse a nuevos corpus especificos.

## Benchmarks y rendimiento

Datos medidos por el autor en un conjunto de test reservado (nunca visto en entrenamiento): 64 turnos de atencion al cliente en egipcio, 649 palabras de referencia.

| Metrica | Valor |
|---|---|
| Word error rate (WER) | 44,68 % |
| Character error rate (CER) | 23,16 % |

Ejemplo cualitativo incluido en la model card:

| Referencia | Salida del modelo |
|---|---|
| "أيوه يا فندم، المجموع 80 جنيه، وعندنا خدمة 10 جنيه." | "أيو ي ندم، المجموع 8 جنيه، وعندنا خدما 10 جنيه." |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo esta pensado para ejecutarse en CPU. Los pesos ocupan 3,7 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU en tiempo real o mas rapido segun el autor. Cualquier GPU consumer (por ejemplo RTX 4090) podria ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer y en CPU de gama baja o dispositivos embebidos.
- Opciones de despliegue: PyTorch con `torch` y `numpy` mediante `see_stt.py` (`load_model` y `transcribe`); descarga con `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR de este tipo).
- Latencia y throughput estimados: no disponible (el autor indica ejecucion en CPU en tiempo real o mas rapida, sin cifras concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| See-stt 1M | 958.103 | Audio mono 16 kHz, log-mel 80 bandas | WER 44,68 % / CER 23,16 % (dominio egipcio, test propio) | Proprietary-see-ai | Hugging Face (Seeaixyz/see-stt-1m) |
| AuroraASR-1M | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base citado por el autor |
| Whisper (OpenAI) | no disponible en la informacion | Audio 16 kHz | no disponible en la informacion | MIT (segun conocimiento general, no verificado en la fuente) | no disponible en la informacion |

No se dispone de datos comparativos detallados en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Precisión experimental: WER de 44,68 % y CER de 23,16 % en el propio dominio de test; el autor reconoce que es un modelo pequeno experimental.
- Rendimiento mucho menor en arabe general o estandar (MSA) fuera del dominio de atencion al cliente egipcio.
- Riesgo de alucinacion y errores en numeros y palabras: el ejemplo de la model card muestra confusiones (80 transcrito como 8, "خدمة" como "خدما").
- Licencia propietaria: no se permite redistribucion ni uso comercial sin permiso escrito de See AI; el modelo base AuroraASR-1M sigue siendo Apache 2.0.
- Vocabulario de salida limitado a 327 tokens, lo que puede afectar a nombres propios, terminologia tecnica o prestamos fuera del dominio.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo ASR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los archivos pueden no estar disponibles o la ficha puede estar incompleta.
- No se documentan sesgos especificos ni evaluaciones fuera del conjunto de test propio.

## Enlaces

- Hugging Face: https://huggingface.co/Seeaixyz/see-stt-1m
- Sitio del autor: https://seeai.xyz
- Modelo base AuroraASR-1M (AuroraAI-Research): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
