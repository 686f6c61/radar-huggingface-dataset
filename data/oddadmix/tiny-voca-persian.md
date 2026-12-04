# oddadmix/tiny-voca-persian

## Resumen

tiny-voca-persian es un modelo de síntesis de voz (text-to-speech) para persa (farsi) desarrollado por el usuario oddadmix. Se trata de un modelo extremadamente compacto, con solo 4,53 millones de parámetros, entrenado desde cero sin pesos preentrenados sobre un corpus de 145 horas de audio sintético tras los controles de alineación. Ofrece dos voces, una masculina (`fa_male`) y otra femenina (`fa_female`), y genera audio a 24 kHz a partir de texto persa en escritura árabe.

El modelo se apoya en la arquitectura y el código de entrenamiento de tiny-voca, de Muhammed Nazeem, publicado bajo licencia Apache-2.0. La cadena de procesamiento incluye un front-end que expande números a palabras, normaliza formas de letras y semiespacios, obtiene la pronunciación (incluida la ezafe) mediante el modelo persian-g2p-tiny y aplica el acento léxico por reglas antes de la síntesis.

Su relevancia radica en la eficiencia: el modelo de voz se ejecuta unas 90 veces más rápido que el tiempo real en un solo hilo de CPU, lo que lo hace apto para despliegues en entornos con recursos muy limitados, sin GPU dedicada. Es un caso claro de TTS de nicho idiomático y bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura de síntesis de voz del proyecto tiny-voca) |
| Parametros totales | 4.530.571 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto frase a frase) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch; sin exportación ONNX todavía) |
| Idiomas soportados | persa (farsi), escritura árabe |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`tiny-voca-persian.pt`, safetensors en el repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura y el código de entrenamiento de tiny-voca, un diseño de TTS compacto. Se entrenó desde cero, sin inicialización a partir de pesos preentrenados, sobre el dataset oddadmix/tiny-voca-persian-dataset, que contiene 145 horas de audio sintético tras los controles de alineación. El checkpoint incluye los pesos, la configuración, una huella del front-end y la calibración de duración (teléfono +0,05 y pausa −0,06).

El front-end de texto es una pieza central del sistema: expande los números a palabras, normaliza las formas de las letras y los semiespacios, y delega la pronunciación, incluida la ezafe, en el modelo persian-g2p-tiny (MIT), al que añade el acento léxico mediante reglas (última sílaba, salvo en verbos con می/نمی, donde recae en la primera). La síntesis produce audio a 24 kHz y procesa el texto de cualquier longitud frase a frase. El G2P se ejecuta en CUDA cuando está disponible, con opción de forzarlo a CPU mediante la variable de entorno `TV_FA_G2P_DEVICE`.

## Capacidades

- Síntesis de voz en persa a partir de texto plano en escritura árabe, con salida a 24 kHz.
- Dos voces seleccionables: masculina (`fa_male`) y femenina (`fa_female`).
- Normalización de texto persa: expansión de números a palabras, normalización de formas de letras y semiespacios.
- Pronunciación con ezafe y acento léxico por reglas mediante el G2P persian-g2p-tiny.
- Control de velocidad (`speed`, con 1.0 como valor normal) y de tono (`pitch_shift`), además de semilla (`seed`) para reproducibilidad.
- Procesamiento de texto de longitud arbitraria, dividido frase a frase.
- Inferencia muy eficiente en CPU: aproximadamente 90 veces más rápido que el tiempo real en un solo hilo, con un coste adicional del G2P de unos 0,15–0,2 s por frase nueva.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo de TTS.

## Casos de uso

- Lectura de contenido web y artículos: el modelo puede convertir texto persa de cualquier longitud en audio, ya que `speak_text` procesa el texto frase a frase, lo que permite narrar páginas completas sin límite de longitud.
- Asistentes de voz para atención al cliente: con dos voces y control de velocidad, se puede integrar en sistemas de respuesta automática en persa que generen respuestas habladas en tiempo real, aprovechando su velocidad de inferencia superior a 90× el tiempo real en CPU.
- Accesibilidad para personas con discapacidad visual: generación de audiolibros o lectura de documentos en persa en dispositivos de bajo consumo, al no requerir GPU.
- Sistemas de anuncios y notificaciones: síntesis de mensajes cortos (confirmaciones de pedido, avisos) con la voz masculina o femenina, como muestra el ejemplo de la model card ("سفارش شما با موفقیت ثبت شد").
- Prototipado e investigación en TTS de bajo recursos: al ser un modelo de 4,53 M de parámetros entrenado desde cero, sirve como base reproducible para experimentos de síntesis en persa con hardware modesto.
- Generación de audio para aplicaciones sin conexión: su ejecución en CPU y su tamaño reducido permiten empaquetarlo en aplicaciones de escritorio o móviles que funcionen sin acceso a servicios en la nube.
- Dooblaje y preproducción de contenidos: generación de pistas de voz provisionales en persa con control de tono y velocidad para maquetas de vídeo o pódcast.

## Benchmarks y rendimiento

La model card incluye una evaluación basada en transcribir el audio generado con Whisper large-v3 y compararlo con el texto de referencia. Los textos de evaluación no se vieron durante el entrenamiento. La columna "recordings" corresponde al audio de las voces de entrenamiento de los mismos textos, transcrito del mismo modo.

| Conjunto | Voz | Error de palabra | Error de carácter | Error de palabra (grabaciones) | Error de carácter (grabaciones) | Duración vs grabaciones |
|---|---|---|---|---|---|---|
| test (50 por voz) | masculina | 11,4% | 2,7% | 16,2% | 4,0% | 1,01 |
| test (50 por voz) | femenina | 12,5% | 2,6% | 18,4% | 4,2% | 1,00 |
| validation (50 por voz) | masculina | 14,6% | 2,9% | 19,5% | 4,5% | 1,00 |
| validation (50 por voz) | femenina | 13,3% | 2,8% | 18,0% | 4,2% | 1,00 |

El autor señala que la ortografía persa de Whisper (semiespacios, palabras unidas) difiere del texto de referencia en muchos puntos, por lo que el error de palabra es alto incluso en las grabaciones; el error de carácter es la métrica más representativa. No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 4,53 M de parámetros el modelo cabe holgadamente en cualquier GPU, pero está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. El G2P puede ejecutarse en CUDA si está disponible, o forzarse a CPU con `TV_FA_G2P_DEVICE=cpu`.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el rendimiento en CPU es de aproximadamente 90× el tiempo real en un solo hilo para el modelo de voz.
- Opciones de despliegue: inferencia directa con PyTorch mediante el código incluido en `code/tiny_voca/` (`load_model` y `speak_text`). No hay exportación ONNX disponible todavía; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia: el G2P añade aproximadamente 0,15–0,2 s por frase nueva en CPU; el resto de la síntesis es muy rápida gracias al factor de 90× sobre tiempo real.
- Dependencias: `torch`, `transformers`, `soundfile` y `huggingface_hub`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos TTS en la información proporcionada. Como referencia estructural, el modelo se basa en tiny-voca de Muhammed Nazeem (Apache-2.0), pero no se aportan métricas comparativas entre ambos.

| Modelo | Parámetros | Idioma | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-persian | 4,53 M | persa | Apache-2.0 | no aplica (TTS) | Hugging Face y Space de demo |
| tiny-voca (base) | no disponible | no disponible | Apache-2.0 | no aplica (TTS) | Hugging Face |
| persian-g2p-tiny (componente G2P) | no disponible | persa | MIT | no aplica (G2P) | Hugging Face |

## Limitaciones y advertencias

- Solo admite persa en escritura árabe; las palabras en escritura latina se omiten.
- El G2P a veces añade una ezafe donde no corresponde o la omite; el acento es por reglas (última sílaba; primera en verbos con می/نمی) y puede no coincidir con la pronunciación natural.
- No hay exportación ONNX disponible para este modelo, lo que limita su despliegue en runtimes no basados en PyTorch.
- Todas las voces son sintéticas, ya que el entrenamiento se realizó sobre audio sintético; esto puede afectar a la naturalidad y a la variedad prosódica.
- Riesgo de errores de pronunciación en nombres propios, préstamos léxicos y términos técnicos no cubiertos por el G2P.
- El error de palabra medido con Whisper es elevado (11,4%–14,6%), aunque el autor atribuye buena parte a diferencias ortográficas del transcriptor; conviene validar la calidad con oyentes nativos antes de producción.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente; el componente G2P tiene licencia MIT independiente.
- El modelo es de diciembre de 2026 según los metadatos, con muy pocas descargas (26) y ningún "like", por lo que su validación por la comunidad es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-persian
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-persian-dataset
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-persian
- Modelo base tiny-voca (Muhammed Nazeem): https://huggingface.co/n4ze3m/tiny-voca
- Modelo G2P persa: https://huggingface.co/mehdi-hf/persian-g2p-tiny
