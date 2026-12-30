# xun/d3-lite-omni

## Resumen

D3 Lite Omni es un experimento de ajuste fino conjunto de voz, visión, decisión y acción en chino, publicado por el usuario xun en Hugging Face. El modelo integra un mismo conjunto de pesos para tres tareas distintas: conversación libre con reconocimiento y síntesis de voz, y control de un simulador con tres entidades (un brazo robótico azul, un brazo robótico rojo y un pato amarillo). El repositorio corresponde a la instantánea del paso 140 de entrenamiento y se distribuye como un único archivo de pesos, `omni.safetensors`, de aproximadamente 3,9 GB en el repositorio.

La relevancia práctica es acotada pero interesante: demuestra un flujo «todo en uno» que no necesita descargar pesos separados de ASR ni de TTS, y que puede ejecutarse localmente en Apple Silicon con PyTorch MPS y MLX usando un cargador personalizado incluido en el propio repositorio. No se publican detalles de arquitectura, número de parámetros ni ventana de contexto, por lo que la evaluación debe basarse en la documentación y las métricas de evaluación incluidas.

La licencia es de tipo «other» (`upstream-component-licenses`), con avisos individuales para cada componente upstream (D3 Lite, CoTinyVLA, Jev, ASR, TTS y Panda). El autor declara explícitamente que el proyecto es solo para investigación privada y pruebas en simulación; los pesos de Jev van acompañados de una nota de licencia CC BY-NC-SA 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con cargador personalizado; se mencionan ramas de decisión y reconocimiento/síntesis de voz) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se menciona que durante el entrenamiento se fijaron una matriz de cuantización y un decodificador de forma de onda) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Otra (`upstream-component-licenses`); Jev con CC BY-NC-SA 4.0; solo investigación privada y simulación |
| Formato de pesos | `omni.safetensors` (safetensors) en la raíz del repositorio |
| Pipeline en Hugging Face | text-to-speech |
| Tamaño del repositorio | 3,9 GB |
| Plataformas de ejecución | Apple Silicon (PyTorch MPS, MLX), Python 3.12 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (tipo de backbone, atención, número de capas o dimensiones). Lo que sí se documenta es que se trata de un ajuste fino conjunto multimodal con tres ramas funcionales: transcripción de audio, escucha/decision (una rama que consume audio directamente para control de simulación) y síntesis de voz, además de la parte de visión y acción para el simulador. Todo ello compartiendo un único conjunto de pesos servido por un cargador propio (`omni_model.Omni`).

El entrenamiento se realizó con datos sintéticos y de simulación: la evaluación de la model card se apoya en 60 nuevas formulaciones de frases sintéticas, 180 comandos regulares, 8 enunciados diarios de voz y 6 pruebas de lectura con reescucha mediante el mismo reconocedor. Los resultados de la tabla de la model card son los siguientes (antes y después del ajuste fino): en dictado de frases nuevas sintéticas, 9/60 y 47/60 frases completas correctas respectivamente; en objetivos triples con frases nuevas, 51/60 en ambos casos; en 180 comandos regulares con tres objetivos correctos, 168 y 169; en dictado de 8 enunciados de voz diaria, 5 en ambos; y en 6 pruebas de lectura reescuchadas, 6 en ambos. El autor advierte que los datos sintéticos y los resultados en simulación no representan el rendimiento con personas reales, en entornos ruidosos ni con brazos robóticos físicos. No se menciona RLHF, DPO ni detalles de cantidad de tokens.

## Capacidades

- Reconocimiento de voz en chino (`transcribe` sobre muestras WAV leídas con `read_wav`).
- Rama de escucha/decisiones que consume audio directamente (`listener().listen(samples)`) para control de simulación.
- Síntesis de voz en chino mediante generación de PCM (`speak`).
- Control de un simulador con tres entidades: brazo robótico azul, brazo robótico rojo y pato amarillo.
- Conversación libre en modo identidad, con entrada de voz y respuesta hablada.
- Interfaz web local (puerto 8766 por defecto) que arranca en silencio.
- Ejecución local en Apple Silicon con PyTorch MPS y MLX.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, matemáticas ni razonamiento avanzado.

## Casos de uso

- Investigación académica en modelos ómnimos para control de robótica en simulación: el modelo consume audio directamente y actúa sobre un entorno MuJoCo, lo que permite estudiar el acoplamiento voz-decisión-acción con un único conjunto de pesos.
- Prototipado de asistentes de voz locales en Apple Silicon: el flujo `identity_chat.py --port 8766` levanta un asistente que transcribe, genera respuesta hablada y responde en audible sin depender de servicios en la nube.
- Demostraciones de control por voz de brazos robóticos simulados: los comandos auditivos en chino se traducen en acciones sobre los brazos azul y rojo y el pato dentro de MuJoCo.
- Evaluación de cuantización fija end-to-end: al entrenar con una matriz de cuantización y un decodificador de forma de onda fijos, el repositorio sirve como caso de estudio de cuantización conjunta de pipeline de voz y decisión.
- Benchmarks reproducibles en tareas de dictado y reescucha: la tabla de evaluación con 60 nuevas formulaciones, 180 comandos y 6 pruebas de lectura permite comparar configuraciones de entrenamiento en un mismo conjunto sintético.
- Base para experimentos comparativos en investigación multimodal de bajo cómputo: al ser un modelo único en un único safetensors y ejecutarse en un portátil Mac, facilita pruebas controladas sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados de evaluación interna publicados en la model card (datos sintéticos y de simulación):

| Prueba | Antes del ajuste fino | Después del ajuste fino |
|---|---:|---:|
| 60 frases nuevas sintéticas, dictado de frase completa correcta | 9 | 47 |
| 60 frases nuevas, tres objetivos correctos | 51 | 51 |
| 180 comandos regulares, tres objetivos correctos | 168 | 169 |
| 8 enunciados diarios de voz, dictado completo correcto | 5 | 5 |
| 6 pruebas de lectura reescuchadas por el mismo reconocedor | 6 | 6 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio completo: 3,9 GB; el archivo principal es `omni.safetensors`.
- Plataforma admitida por el autor: Apple Silicon con Python 3.12, PyTorch MPS y MLX.
- No se especifican requisitos de VRAM ni de unified memory; la ejecución en Apple Silicon sugiere que la memoria unificada del chip debe soportar el peso completo más las activaciones.
- No hay confirmación oficial de ejecución en GPU NVIDIA o AMD.
- No se indican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el cargador es propio del repositorio (`omni_model.Omni`) y la demo se levanta con `identity_chat.py`.
- La latencia y el throughput no se han publicado.
- Pasos de instalación indicados: verificar `SHA256SUMS`, crear un entorno con `python3.12 -m venv`, instalar `requirements-demo.txt` y ejecutar `identity_chat.py --port 8766`.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D3 Lite Omni | Ómnimo multimodal (voz, visión, acción) en chino, simulación MuJoCo | No disponible | No disponible | `upstream-component-licenses`, solo investigación privada / simulación | Repositorio en Hugging Face |
| CoTinyVLA | Componente upstream citado por el autor | No disponible | No disponible | Componente con su propia licencia | Referenciado en avisos del repositorio |
| Jev | Componente upstream citado por el autor | No disponible | No disponible | CC BY-NC-SA 4.0 | Referenciado en avisos del repositorio |
| Otros ómnimos para robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos públicos comparativos de esos componentes ni de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en chino (`zh`); no hay evidencia de calidad en otros idiomas.
- Los resultados proceden de voz sintética y simulación; el propio autor advierte que no representan rendimiento con personas reales, entornos ruidosos ni brazos robóticos físicos.
- Riesgo de alucinación y errores de transcripción no cuantificado en la documentación; la tasa de dictado correcto en 60 frases nuevas tras el ajuste es de 47/60.
- Muchos scripts del directorio `code` dependen de datos de entrenamiento originales o de versiones de modelo antiguas que no se distribuyen en esta reproducción solo para inferencia.
- Restricciones de licencia severas: `upstream-component-licenses`, con notas individuales por componente, Jev con CC BY-NC-SA 4.0, y uso declarado solo para investigación privada y pruebas de simulación. No hay autorización documentada para uso comercial.
- El modelo requiere un cargador personalizado; no se ha verificado compatibilidad con stacks estándar.
- No se publican datos de sesgos, número de parámetros, ni longitud de contexto, lo que dificulta estimar costes en producción.
- El aviso del repositorio indica que la interfaz web arranca en silencio; la experiencia de usuario puede requerir configuración manual.

## Enlaces

- Repositorio del modelo: https://huggingface.co/xun/d3-lite-omni
- Licencia de Jev (aviso): https://huggingface.co/xun/d3-lite-omni/blob/main/notices/jev.md
- Nota de licencia CC BY-NC-SA 4.0 de los pesos de Jev: https://huggingface.co/xun/d3-lite-omni/blob/main/code/jev/LICENSE
- Avisos de terceros del componente Jev: https://huggingface.co/xun/d3-lite-omni/blob/main/code/jev/THIRD_PARTY_NOTICES.md
- Nota de componente D3 Lite: https://huggingface.co/xun/d3-lite-omni/blob/main/notices/d3.md
- Nota de componente CoTinyVLA: https://huggingface.co/xun/d3-lite-omni/blob/main/notices/cotiny.md
- Nota de componente ASR: https://huggingface.co/xun/d3-lite-omni/blob/main/notices/asr.md
- Nota de componente TTS: https://huggingface.co/xun/d3-lite-omni/blob/main/notices/tts.md
- Licencia del componente Panda: https://huggingface.co/xun/d3-lite-omni/blob/main/code/unified_data/arm/panda/LICENSE
- Documentación de entrenamiento: https://huggingface.co/xun/d3-lite-omni/blob/main/code/OMNI_TRAINING.md
- Evaluación por ítem: https://huggingface.co/xun/d3-lite-omni/blob/main/evaluation/comparison.json
- Registro de entrenamiento: https://huggingface.co/xun/d3-lite-omni/blob/main/evaluation/progress.json
- Verificación de pesos: https://huggingface.co/xun/d3-lite-omni/blob/main/evaluation/audit.json
