# ymelka/tiny-voca-french

## Resumen

tiny-voca-french es un modelo de síntesis de voz (text-to-speech) en francés desarrollado por el usuario ymelka, construido sobre el proyecto tiny-voca. Se trata de un modelo extremadamente compacto: 4.534.219 parámetros en total, incluyendo el generador de forma de onda, entrenado desde cero sobre 55,6 horas de audio en francés. Su principal atractivo es la eficiencia: según el autor, funciona aproximadamente 30 veces más rápido que el tiempo real en cuatro hilos de CPU, lo que lo hace viable en entornos sin GPU.

El modelo ofrece cinco voces (tres femeninas y dos masculinas) y genera audio mono a 24 kHz. La entrada de texto se convierte a fonemas mediante eSpeak NG con reglas adicionales específicas del francés para gestionar liaisons, elisiones y errores de pronunciación del motor fonemizador. No utiliza pesos preentrenados: todo el entrenamiento parte de cero, en 90.351 pasos sobre dos GPU T4.

Es relevante para desarrolladores que necesitan TTS ligero en producción, en dispositivos con recursos limitados o en pipelines donde el coste computacional y la latencia importan más que la naturalidad absoluta. Su licencia Apache-2.0 facilita la integración comercial, aunque el alcance queda restringido al idioma francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS construido sobre tiny-voca; incluye generador de forma de onda) |
| Parametros totales | 4.534.219 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta texto de cualquier longitud, procesado oración a oración) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en float32) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), float32 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo TTS construido sobre tiny-voca e incluye un generador de forma de onda. El modelo completo suma 4.534.219 parámetros y fue entrenado desde cero, sin pesos preentrenados, durante 90.351 pasos sobre dos GPU T4. La salida es audio mono a 24 kHz.

El pipeline de entrada convierte el texto a fonemas con eSpeak NG (versión 1.51) y aplica reglas específicas del francés para corregir liaisons, elisiones y palabras mal pronunciadas por el fonemizador. El corpus de entrenamiento comprende 58.557 clips (55,6 horas) procedentes de frases de Common Voice (CC0), prompts de SIWIS (CC BY 4.0) y plantillas propias para números, fechas, horas y precios. El audio de las voces F1 y M1 se generó con Qwen3-TTS-12Hz-1.7B (Apache-2.0); el de GF2 y NM con Gemini TTS; y el de SW proviene de grabaciones reales de SIWIS. Cada clip se alineó forzosamente a sus fonemas y se descartaron los que el alineador no pudo ubicar. No se menciona uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en francés con cinco voces: F1 (femenina), M1 (masculina), GF2 (femenina), NM (masculina) y SW (femenina).
- Generación de audio mono a 24 kHz.
- Procesamiento de texto de cualquier longitud, leído oración a oración.
- Expansión de títulos y abreviaturas (por ejemplo, « M. »), y lectura de números en palabras mediante eSpeak NG.
- Reglas francesas para liaisons, elisiones y corrección de pronunciaciones erróneas del fonemizador.
- Control de velocidad de habla (`--speed`), desplazamiento de tono (`--pitch-shift`) y rango de tono (`--pitch-range`).
- Entrada desde texto directo o desde archivo (`--text-file`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en francés en aplicaciones móviles o de escritorio: el modelo cabe en 18,2 MB de pesos y funciona en CPU, por lo que puede integrarse en apps sin dependencia de servidores externos.
- Sistemas de accesibilidad para personas con discapacidad visual: la síntesis rápida (30x tiempo real en cuatro hilos) permite leer pantallas o documentos largos con baja latencia.
- Asistentes de voz embebidos en dispositivos de recursos limitados (Raspberry Pi, routers, electrodomésticos): los 4,5M de parámetros y la inferencia en CPU lo hacen viable donde un modelo TTS grande no cabría.
- Generación de avisos y notificaciones automatizadas en francés: anuncios de transporte, recordatorios o alertas con texto dinámico, procesado oración a oración.
- Prototipado y pruebas de UX de voz: permite iterar rápidamente sobre guiones y variantes de voz (cinco opciones) sin coste de GPU.
- Preproducción de audiolibros o pódcasts en francés: generación de borradores de narración con control de velocidad y tono antes de una locución profesional.
- Investigación en TTS de bajo coste: al ser entrenado desde cero y con licencia Apache-2.0, sirve como base reproducible para experimentos de síntesis en otras lenguas o dominios.

## Benchmarks y rendimiento

La model card menciona una evaluación de inteligibilidad mediante un modelo ASR (jonatasgrosman/wav2vec2-large-xlsr-53), pero el texto proporcionado se interrumpe y no incluye los resultados numéricos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, los pesos float32 ocupan aproximadamente 18,2 MB, por lo que la VRAM necesaria es mínima (inferior a 1 GB en cualquier caso).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor entrenó con dos T4, pero la inferencia no requiere GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor reporta unas 30 veces el tiempo real en cuatro hilos de CPU.
- Opciones de despliegue: el paquete `tiny-voca` (fork `french-v1`) con el módulo `tiny_voca.infer`; requiere eSpeak NG 1.51 instalado en el sistema. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 30x tiempo real en cuatro hilos de CPU según el autor; no se proporcionan cifras de latencia por frase ni de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia cualitativa, se puede contrastar con otros sistemas TTS, pero sin cifras verificadas:

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-voca-french | 4,5M | Francés | Apache-2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B | 1.700M | No disponible | Apache-2.0 | No disponible en la información |
| eSpeak NG (sintetizador) | No aplica | Múltiples | GPL | Sistema |

No disponible para una comparación cuantitativa de rendimiento, contexto o calidad.

## Limitaciones y advertencias

- Solo soporta francés; no hay capacidades multilingües.
- La voz SW, entrenada con grabaciones de una persona real (SIWIS, CC BY 4.0), es la menos inteligible de las cinco según el autor.
- Las voces F1, M1, GF2 y NM son sintéticas y no imitan a ninguna persona real, pero su audio de entrenamiento proviene de otros modelos TTS (Qwen3-TTS y Gemini TTS), lo que puede introducir sesgos o artefactos heredados.
- El audio de entrenamiento no se publica, lo que limita la reproducibilidad completa.
- Dependencia de eSpeak NG 1.51: otras versiones pueden fonemizar algunas palabras de forma distinta y degradar la pronunciación.
- Riesgo de alucinación acústica o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento (nombres propios, términos técnicos, extranjerismos).
- La evaluación de inteligibilidad se realizó con un modelo ASR, no con juicios humanos; los resultados numéricos no están disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las obligaciones derivadas del corpus SIWIS (CC BY 4.0) si redistribuye la voz SW.
- No es adecuado para tareas de razonamiento, generación de texto, código ni agentes: es exclusivamente un modelo de síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ymelka/tiny-voca-french
- Demo en el navegador: https://huggingface.co/spaces/ymelka/tiny-voca-french
- Código (fork con rama french): https://github.com/yoch/tiny-voca/tree/french-v1
- Proyecto original tiny-voca: https://github.com/n4ze3m/tiny-voca
- Corpus SIWIS: no disponible enlace directo en la información proporcionada
- Modelo ASR de evaluación: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53
