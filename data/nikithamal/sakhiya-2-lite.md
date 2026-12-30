# NikitHamal/sakhiya-2-lite

## Resumen

Sakhiya 2 Lite es un modelo de síntesis de voz (text-to-speech) para nepalí (código `ne`) desarrollado por Nikit Hamal. Se trata de un modelo muy compacto de aproximadamente 991.000 parámetros (0,99 M) que combina un codificador-decodificador neuronal con el sintetizador acústico de fuente-filtro `LayaSF`, y se distribuye tanto en formato ONNX cuantizado en INT8 (1,10 MB) como en GGUF Q8_0 (1,06 MB).

El modelo resuelve la conversión de texto nepalí a audio a 24 kHz mono con un coste computacional mínimo: en CPU alcanza un factor de tiempo real (RTF) de 0,104x según los datos de la model card, lo que permite integrarlo en navegador, dispositivos de bajo consumo o servidores sin GPU. En una prueba cerrada de 32 prompts en nepalí reporta un WER del 11,11% y un CER del 2,36%.

Su relevancia actual radica en que el nepalí cuenta con muy pocos recursos open source de TTS de tamaño reducido, y este modelo ofrece una alternativa ligera y desplegable localmente, aunque su licencia restringe el uso a fines no comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acústico de fuente-filtro (`LayaSF`) |
| Parametros totales | ~991K (metadatos del Hub: 997.838) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de texto) |
| Tipos de cuantizacion | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) únicamente |
| Licencia | Sakhiya Preview Model License v2.0 (solo uso no comercial) |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`), GGUF (`model.q8_0.gguf`), `config.json` |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos neuronales: `laya_enc.int8.onnx` (codificador de fonemas y prosodia, 402 KB en INT8) y `laya_dec.int8.onnx` (decodificador de parámetros acústicos, 698 KB en INT8). La salida del decodificador alimenta `LayaSF`, un sintetizador de fuente-filtro (source-filter) que genera la forma de onda a partir de parámetros DSP definidos en `config.json`. La muestra de audio se produce a 24.000 Hz en mono.

Los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card únicamente documenta una evaluación cerrada sobre 32 prompts en nepalí con un WER del 11,11% y un CER del 2,36%, así como un factor de tiempo real de 0,104x en CPU con ONNX. No se describe ninguna innovación técnica adicional más allá del enfoque híbrido neuronal + fuente-filtro que reduce el tamaño de pesos por debajo de 2 MB.

## Capacidades

- Aplicaciones de chat conversacional multilingüe con moderación de contenido.
- Conversión de texto nepalí a voz a 24 kHz mono.
- Ejecución en navegador mediante el SDK JavaScript (`sakhiya.js`) publicado por el autor.
- Ejecución en servidor con ONNX Runtime usando los pesos INT8 y el `config.json`.
- Ejecución con GGUF Q8_0 (1,06 MB).
- Síntesis en CPU con RTF 0,104x.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de TTS, no de lenguaje).
- No incluye capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- **Lectura de noticias y contenidos en nepalí**: integrar el modelo en una aplicación web que convierta artículos en nepalí a audio en el navegador mediante el SDK JavaScript, aprovechando que los pesos INT8 ocupan 1,10 MB y no requieren GPU.
- **Accesibilidad para personas con discapacidad visual**: usar el modelo en dispositivos de bajo consumo o navegadores para leer en voz alta interfaces y textos en nepalí, con latencia reducida gracias al RTF de 0,104x en CPU.
- **Servicios de mensajería con respuesta por voz**: generar respuestas habladas en nepalí para bots de atención en comunidades con baja alfabetización digital, ejecutando la inferencia en servidor con ONNX Runtime.
- **Contenido educativo**: producir locuciones de apoyo para materiales didácticos en nepalí sin depender de servicios en la nube, ya que el modelo se despliega localmente.
- **Prototipos de investigación en TTS de bajos recursos**: emplear los módulos `laya_enc`/`laya_dec` y `LayaSF` como base para experimentar con síntesis fuente-filtro en lenguas con pocos datos, respetando la prohibición de entrenar otros modelos de voz sobre las salidas o pesos.
- **Aplicaciones offline en zonas con conectividad limitada**: incrustar el modelo GGUF Q8_0 (1,06 MB) en aplicaciones de escritorio o móviles que requieran generación de voz sin conexión.
- **Demos interactivas en web**: reproducir el patrón del demo público del autor para validar la calidad de la voz antes de integrarla en un producto.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER | 11,11% | Benchmark cerrado de 32 prompts en nepalí |
| CER | 2,36% | Benchmark cerrado de 32 prompts en nepalí |
| Factor de tiempo real (RTF) | 0,104x | CPU, ONNX |
| Frecuencia de muestreo | 24.000 Hz | Mono |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas anteriores.

## Requisitos de hardware

- **VRAM**: no requerida; el modelo está pensado para ejecución en CPU.
- **GPU recomendadas**: no disponibles; el despliegue documentado es en CPU y navegador.
- **Compatibilidad con GPU de consumo**: no disponible; no se documenta soporte GPU.
- **Opciones de despliegue**: ONNX Runtime (`laya_enc.int8.onnx` + `laya_dec.int8.onnx`), GGUF Q8_0, y SDK JavaScript en navegador (`sakhiya.js`).
- **Latencia y throughput**: RTF de 0,104x en CPU con ONNX, lo que implica que un segundo de audio se sintetiza en aproximadamente 0,104 segundos de cómputo.
- **Almacenamiento**: 1,10 MB en ONNX INT8 y 1,06 MB en GGUF Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya 2 Lite | ~991K | Nepalí (`ne`) | ONNX, GGUF | Sakhiya Preview Model License v2.0 (no comercial) | Hugging Face, GitHub, demo web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de TTS en nepalí de tamaño similar en la documentación proporcionada.

## Limitaciones y advertencias

- **Licencia no comercial**: la Sakhiya Preview Model License v2.0 solo permite uso personal, educativo y de investigación; requiere atribución ("Voice by Sakhiya" y enlace al repositorio) y prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con las salidas o los pesos, y suplantar identidades.
- **Idioma único**: solo soporta nepalí (`ne`); no hay evidencia de cobertura multilingüe.
- **Alcance de evaluación limitado**: las métricas de WER/CER proceden de un benchmark cerrado de solo 32 prompts, por lo que la generalización a dominios y vocabularios amplios no está demostrada.
- **Riesgo de alucinación en TTS**: como todo sistema de síntesis, puede producir prononciaciones incorrectas o prosodia atípica en texto fuera de distribución; no hay datos sobre manejo de números, siglas o préstamos.
- **Sin soporte documentado de GPU ni de frameworks de alto nivel**: no hay integración con vLLM, TGI, llama.cpp u Ollama; el despliegue requiere ONNX Runtime o el SDK propio.
- **No es un modelo de lenguaje**: no admite razonamiento, tool calling ni contexto textual; cualquier expectativa en ese sentido es inadecuada.
- **Datos de entrenamiento no públicos**: no se documenta la composición del corpus ni posibles sesgos de la voz o del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-lite
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- SDK JavaScript: https://nikithamal.github.io/Sakhiya/sakhiya.js
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Sintetizador de referencia (`laya_sf.js`): https://github.com/NikitHamal/Sakhiya/tree/main/docs
