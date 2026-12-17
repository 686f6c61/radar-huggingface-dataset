# wxzyd123/ROSETok

## Resumen

ROSETok es un tokenizador de voz (speech tokenizer) robusto desarrollado por investigadores de la Shenzhen International Graduate School de la Universidad de Tsinghua y de la Universidad de Correos y Telecomunicaciones de Pekín. Su contribución principal es doble: por un lado, presenta T-SemAttack, un ataque semántico transferible que demuestra que los tokenizadores de voz convencionales son vulnerables a perturbaciones adversarias; por otro, propone ROSETok como defensa, combinando entrenamiento con ruido y destilación semántica para preservar tanto la reconstrucción de la señal como las representaciones semánticas bajo ruido y ataques.

El modelo sigue una arquitectura de códec neuronal basada en DAC (Descript Audio Codec) con cuantización vectorial residual (RVQ) de 9 libros de códigos, y se publica en dos variantes: ROSETok-Base, entrenado sobre aproximadamente 96,7k horas de voz en inglés y chino, y ROSETok-AAF, ajustado con ejemplos adversarios generados por T-SemAttack. Emplea Whisper large-v3 como profesor semántico durante el entrenamiento.

Es relevante ahora porque los tokenizadores de voz son la base de los modelos de audio a gran escala (TTS, ASR, modelos de voz conversacionales), y su robustez frente a perturbaciones había recibido poca atención. El trabajo ha sido aceptado en NeurIPS 2026 y se distribuye con licencia MIT, lo que facilita su adopción en investigación y en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal basado en DAC con cuantización vectorial residual (RVQ) |
| Parametros totales | No disponible (checkpoint de ~2,86 GB por variante, incluye el profesor semántico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio, no de lenguaje) |
| Tipos de cuantizacion | Cuantización vectorial residual: 9 libros de códigos de 1024 entradas y dimensión 8 |
| Idiomas soportados | Inglés y chino |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pth`) con diccionario `metadata` y `state_dict` |

## Arquitectura y entrenamiento

ROSETok utiliza un codificador y un decodificador inspirados en DAC con zancadas (strides) de 2, 4, 5 y 8, lo que produce un hop size de 320 muestras a 16 kHz (50 tramas por segundo). La dimensión de características del codificador es 1280 y la cuantización se realiza mediante RVQ con 9 libros de códigos de 1024 entradas cada uno y dimensión 8. La entrada es voz mono a 16 kHz.

El entrenamiento de ROSETok-Base se realizó sobre aproximadamente 96,7k horas de voz en inglés y chino procedentes del dataset Emilia, aplicando aumento de datos con ruido gaussiano y destilación semántica desde Whisper large-v3. La segunda etapa, ROSETok-AAF, parte de ROSETok-Base y se ajusta con 2.000 enunciados de LibriSpeech perturbados mediante T-SemAttack. La innovación técnica destacable es precisamente el par ataque-defensa: T-SemAttack es un ataque semántico transferible que degrada las representaciones de tokenizadores de voz, y ROSETok demuestra que el entrenamiento con ruido y la destilación semántica mantienen la reconstrucción y la semántica bajo esas perturbaciones.

## Capacidades

- Tokenización de voz: convierte audio mono a 16 kHz en códigos discretos mediante RVQ (9 libros de 1024 entradas).
- Reconstrucción de audio: el decodificador regenera la señal de voz a partir de los códigos discretos.
- Extracción de características semánticas: devuelve características pre-cuantización (`encoded`) y post-cuantización (`z`), además de latentes proyectados.
- Robustez frente a ruido y ataques adversarios: el entrenamiento con ruido gaussiano y el ajuste con T-SemAttack preservan la calidad de reconstrucción y la información semántica.
- Soporte multilingüe limitado a inglés y chino.
- No es un modelo generativo de lenguaje: no ofrece tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Front-end de modelos de voz a gran escala: ROSETok puede actuar como tokenizador de entrada para modelos de lenguaje de audio, convirtiendo voz en códigos discretos que alimentan un transformer autorregresivo, con la ventaja de que los códigos son estables incluso con ruido de fondo.
- Sistemas de texto a voz (TTS): los códigos discretos y el decodificador permiten reconstruir voz de alta fidelidad; la variante AAF es adecuada en entornos donde la señal de referencia puede estar contaminada.
- Codificación eficiente para transmisión de voz: con 50 tramas por segundo y 9 libros de códigos, el modelo ofrece una representación compacta útil para compresión y transmisión en redes con ancho de banda limitado.
- Investigación en seguridad de modelos de audio: T-SemAttack y los checkpoints publicados permiten reproducir ataques y evaluar defensas en pipelines de tokenización de voz.
- Preprocesado robusto para ASR: la extracción de características semánticas destiladas de Whisper large-v3 puede servir como representación intermedia resistente al ruido en sistemas de reconocimiento de voz.
- Evaluación de robustez en producción: el par Base/AAF permite comparar el comportamiento de un tokenizador estándar frente a uno endurecido ante perturbaciones, útil para decidir qué variante desplegar en entornos adversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint completo pesa aproximadamente 2,86 GB por variante, pero la inferencia solo carga los parámetros `encoder.*`, `quantizer.*` y `decoder.*`, por lo que el uso real de memoria es menor que el tamaño del fichero.
- GPU recomendadas: no disponible. El código de ejemplo usa CUDA si está disponible y CPU en caso contrario, lo que indica que el modelo puede ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado que el checkpoint completo ocupa menos de 3 GB y la inferencia descarta el profesor semántico, pero no se proporcionan cifras oficiales de VRAM.
- Opciones de despliegue: implementación propia en PyTorch disponible en el repositorio GitHub `wxzyd123/T-SemAttack`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un códec de audio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROSETok (Base / AAF) | Códec de voz con RVQ robusto | No disponible (~2,86 GB por checkpoint con profesor) | No aplica | MIT | Hugging Face y GitHub |
| DAC (Descript Audio Codec) | Códec de voz con RVQ | No disponible en la información | No aplica | No disponible en la información | Público |
| EnCodec (Meta) | Códec de voz con RVQ | No disponible en la información | No aplica | No disponible en la información | Público |
| SpeechTokenizer | Tokenizador de voz con destilación semántica | No disponible en la información | No aplica | No disponible en la información | Público |

No se dispone de datos comparativos de rendimiento entre ROSETok y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento se limita a inglés y chino, lo que puede introducir sesgos lingüísticos y de dominio.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la reconstrucción de audio puede degradarse en condiciones fuera de distribución.
- Limitaciones de contexto o idioma: solo inglés y chino; entrada restringida a voz mono a 16 kHz.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación habitual de incluir el aviso de copyright.
- Caveats para producción: los checkpoints incluyen el profesor semántico de entrenamiento (Whisper large-v3), por lo que es necesario filtrar las claves `encoder.*`, `quantizer.*` y `decoder.*` al cargar el modelo; el código de inferencia depende de la implementación del repositorio T-SemAttack y de un fichero de configuración (`config/rosetok_16khz.yml`). El modelo no es un generador de texto ni soporta tool calling, por lo que no debe confundirse con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/wxzyd123/ROSETok
- Paper (arXiv): https://arxiv.org/abs/2611.14929
- Repositorio GitHub: https://github.com/wxzyd123/T-SemAttack
- Demo de audio: https://wxzyd123.github.io/t-semattack/
- Página NeurIPS 2026: https://neurips.cc/virtual/2026/poster/149645
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
