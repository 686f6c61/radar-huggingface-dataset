# SamLegion888/brain2motion2-nano

## Resumen

brain2motion2-nano es un modelo de generacion de movimiento humano a partir de senales EEG de cuero cabelludo, desarrollado por SamLegion888 y publicado bajo licencia MIT. Convierte una ventana de 8 segundos de EEG de 128 canales muestreada a 250 Hz en 8 segundos de movimiento corporal superior a 30 fps: rotacion del pecho, posiciones de ambas munecas y rotaciones de ambas manos, en total 24 canales de salida por fotograma.

El modelo tiene 20,89 millones de parametros y emplea una arquitectura transformer de 16 bloques con dimension 256 y 8 cabezas, combinada con un modelo generativo de flow matching condicional con interpolante lineal y 50 pasos de Euler. El codificador de EEG usa dos bloques convolucionales con kernel 7 y stride 4 que producen 62,5 tokens por segundo (500 tokens por ventana). La condicion de EEG se calcula una vez por ventana y se reutiliza en cada paso de muestreo, lo que reduce el coste computacional.

Es relevante como research preview de bajo coste: una ventana de 8 segundos se infiere en 1,8 s en CPU de portatil con 50 pasos, o 0,45 s con 10 pasos. El autor advierte explicitamente de que el movimiento generado es plausible y sigue la forma de la accion registrada, pero no es lo bastante preciso para tratarse como una medicion de lo que hizo la persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (16 bloques, dim 256, 8 cabezas, FFN 1024, RoPE con theta = 100) con codificador convolucional de EEG y flow matching condicional |
| Parametros totales | 20,89 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 s de EEG (2000 muestras a 250 Hz, 500 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16, muestreo en float32) |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa EEG de 128 canales a 250 Hz en ventanas de 2000 muestras (8 s). El codificador consta de dos bloques convolucionales con kernel 7 y stride 4, que generan 62,5 tokens por segundo (500 tokens por ventana). El backbone es un transformer de 16 bloques con dimension 256, 8 cabezas de atencion, FFN de 1024 y RoPE con theta = 100. La generacion de movimiento usa flow matching condicional con interpolante lineal y 50 pasos de Euler. Las claves y valores de la condicion de EEG se calculan una sola vez por ventana y se reutilizan en todos los pasos de muestreo.

El entrenamiento se realizo sobre el dataset HumanCOIN, nivel L3 (cognition tier). El checkpoint corresponde a la epoca 5 de 5, paso 5930, seleccionado por perdida de validacion. El preprocesado de entrada incluye: eliminacion de canales auxiliares (VEOG, HEOG, EKG, EMG), remuestreo a 250 Hz por interpolacion lineal, filtro Butterworth de cuarto orden paso banda 0,5-45 Hz en fase cero, notch de 50 Hz con Q 30, y estandarizacion por canal con recorte a ±6. El orden de canales importa; la amplitud absoluta no.

## Capacidades

- Generacion de movimiento humano de tren superior a partir de EEG: rotacion del pecho, posicion de muneca izquierda y derecha, y rotacion de mano izquierda y derecha (24 canales, 30 fps).
- Salida en representacion de rotacion 6-D de Zhou et al. (2019), convertible a matriz de rotacion mediante ortonormalizacion de Gram-Schmidt.
- Generacion de movimiento plausible condicionada a la forma de la accion registrada en el EEG.
- Inferencia en CPU y GPU; el modelo usa bfloat16 para pesos y float32 para muestreo.
- Soporte de ventanas deslizantes con cross-fading para grabaciones mas largas de 8 segundos (hop de 1 s, ventana de 240 fotogramas).
- Promediado de multiples muestras por ventana para reducir el jitter fotograma a fotograma.
- No dispone de tool calling, agentes, capacidades multilingues ni modos de thinking.

## Casos de uso

- Investigacion en interfaces cerebro-computador: el modelo permite explorar la relacion entre patrones de EEG de cuero cabelludo y movimiento corporal sin necesidad de equipos de captura de movimiento, usando HumanCOIN como referencia.
- Prototipado de animacion controlada por senal cerebral: la salida en 24 canales con rotaciones 6-D se puede aplicar directamente a un armature para renderizar sobre un personaje riggeado, lo que facilita demos de neuroanimacion.
- Rehabilitacion y neurorrehabilitacion: como research preview, puede servir para experimentos de decodificacion motora en pacientes con movilidad reducida, siempre que no se use como medicion clinica.
- Generacion de datos sinteticos de movimiento: el modelo puede producir trayectorias de movimiento condicionadas a EEG para aumentar datasets de entrenamiento en tareas de decodificacion motora.
- Analisis de correlacion EEG-movimiento en estudios de neurociencia: el modelo permite generar hipotesis sobre que patrones de EEG se asocian a que componentes del movimiento.
- Educacion y divulgacion: el bajo coste computacional (1,8 s por ventana en CPU de portatil) permite ejecutar demos interactivas en entornos academicos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 20,89 M de parametros en bfloat16 (aproximadamente 42 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con soporte de PyTorch; no se requiere A100 ni H100. Una RTX 4090 o similar es sobrada.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el modelo usa la libreria `brain2motion` con `safetensors` y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,8 s por ventana de 8 s en CPU de portatil con 50 pasos de Euler; 0,45 s con 10 pasos. No se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un research preview: el autor advierte de que el movimiento es plausible pero no lo bastante preciso para tratarse como una medicion de lo que hizo la persona.
- El modelo no sabe donde se situa la ventana de 8 segundos dentro de una grabacion mas larga; siempre predice una ventana que empieza en el mismo instante que el EEG de entrada.
- El orden de los canales de EEG importa; un orden incorrecto produce resultados invalidos.
- La estandarizacion es por grabacion, por lo que la amplitud absoluta del EEG no importa, pero si la consistencia del preprocesado.
- El modelo fue entrenado sobre HumanCOIN nivel L3; su generalizacion a otros datasets o configuraciones de EEG no esta documentada.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Licencia MIT: permite uso comercial, pero al ser un research preview no hay garantias de idoneidad para produccion.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero el movimiento generado puede ser plausible sin corresponder a la accion real.

## Enlaces

- Hugging Face: https://huggingface.co/SamLegion888/brain2motion2-nano
- Paper referenciado en tags: arxiv:2611.26434 (no se ha podido verificar el contenido)
- Repositorio de la libreria `brain2motion`: no disponible como enlace directo en la informacion proporcionada
