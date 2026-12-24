# raratu/Onsei-Irodori-PDD-MLX-FP16

## Resumen

Onsei-Irodori-PDD-MLX-FP16 es una conversion no oficial a MLX en precision FP16 del paquete de modelos de sintesis de voz en japones Irodori TTS, desarrollado originalmente por DeNA en colaboracion con Aratako. El repositorio, publicado por el usuario raratu, empaqueta los checkpoints destilados PDD (Perceptual Diffusion Decoder) de las versiones v4.1 y v5 en sus variantes de 2 y 4 pasos, junto con el decodificador Semantic-DACVAE-Japanese-32dim destilado, para su uso en el runtime NagiVoice sobre Apple Silicon y dispositivos iOS.

El modelo resuelve la generacion de voz sintetica en japones a partir de texto plano o de descripciones de voz, con un pipeline text-to-speech distribuido en cuatro configuraciones de decodificador (w384 y w768, a 24 y 48 kHz). Su relevancia actual reside en que habilita la inferencia local de TTS japones de baja latencia en hardware de Apple sin GPU dedicada, aunque a costa de una conversion que altera la disposicion de convoluciones y omite pesos auxiliares del modelo original.

El repositorio ocupa 4,5 GB y no es cargable mediante un pipeline generico de Transformers: requiere el runtime Swift MLX correspondiente y verificar los ficheros frente al `manifest.json` incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; TTS destilado con denoiser de difusion (PDD, 2 y 4 pasos) y decodificador DACVAE semantico de 32 dimensiones |
| Parametros totales | No disponible (el repo pesa 4,5 GB en FP16, lo que incluye varios checkpoints y decodificadores) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (float16 little-endian, tablas de 768 columnas en ficheros `.f16.bin`) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (con avisos Apache-2.0 heredados del decodificador DACVAE) |
| Formato de pesos | Binarios float16 propios (`.f16.bin`) organizados por `manifest.json`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete agrupa cuatro checkpoints PDD destilados: v4.1 y v5, cada uno en variantes de 2 y 4 pasos, que emplean pesos distintos. Cada checkpoint se combina con uno de los cuatro decodificadores w384 o w768 a 24 o 48 kHz. La conversion a MLX FP16 almacena las matrices grandes en float16, pliega el schedule fijo y la modulacion dentro de cada denoiser, empaqueta las proyecciones de atencion y MLP, comparte los codificadores entre los distintos conteos de pasos y separa las filas de la tabla de embeddings. Ademas, cambia la disposicion de las convoluciones y sustituye la convolucion transpuesta por proyeccion con overlap-add.

Los modelos originales proceden de la coleccion de modelos destilados de Irodori TTS de DeNA, con pesos y tokenizador de Aratako (Irodori-TTS-v4.1-Small y v5-Small) y ModernBERT-ja de 310 millones de parametros de SB Intuitions, cubiertos por licencias MIT. El decodificador destilado deriva de Semantic-DACVAE-Japanese-32dim, con ancestro `facebook/dacvae-watermarked` bajo Apache-2.0. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Sintesis de voz en japones a partir de texto plano.
- Control mediante descripciones de voz (voice descriptions), usando pesos de caption y la tabla de caption de v5 cuando corresponde.
- Cuatro configuraciones de salida de audio: decodificadores w384 y w768 a 24 kHz y 48 kHz.
- Decodificacion destilada en 2 o 4 pasos, lo que permite elegir entre menor latencia y mayor fidelidad.
- Ejecucion en Apple Silicon e iOS mediante MLX y un runtime Swift compatible (NagiVoice).
- Verificacion de integridad de ficheros mediante SHA-256 frente a `manifest.json`.
- No soporta etiquetas de entrada (input tags), clonacion de voz ni continuacion de audio.

## Casos de uso

- Audiolibros y narracion en japones: el modelo convierte texto plano en voz sintetica con control de estilo mediante descripciones, adecuado para generar capitulos completos por lotes en un Mac con Apple Silicon.
- Interfaces de voz en aplicaciones iOS: las variantes de 2 pasos y decodificador w384 a 24 kHz reducen el coste de inferencia y encajan en el presupuesto de memoria de un dispositivo movil.
- Aplicaciones de accesibilidad: lectura de texto en voz alta para usuarios con discapacidad visual, con instalacion local y sin dependencia de servicios en la nube.
- Prototipado de asistentes conversacionales: permite evaluar voces y estilos en local antes de integrar un TTS en produccion, verificando latencia y calidad de audio a 24 o 48 kHz.
- Generacion de contenido educativo y multimedia: narracion de tutoriales o material didactico en japones con diferentes voces descritas por texto.
- Investigacion en sintesis de voz y destilacion: los checkpoints de 2 y 4 pasos y los decodificadores w384/w768 permiten comparar el compromiso entre pasos de denoising, tamano de decodificador y frecuencia de muestreo.
- Pruebas de integracion en pipelines MLX: sirve como banco de pruebas para el runtime Swift MLX y para medir throughput en distintos modelos de chip de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 4,5 GB en FP16, pero solo se instalan los ficheros seleccionados segun el `manifest.json`, por lo que el espacio necesario en disco depende de la configuracion elegida.
- Hardware objetivo: Apple Silicon (chips de la familia M) y dispositivos iOS compatibles con MLX.
- No se indica VRAM o memoria unificada minima en la informacion disponible; la variante recomendada para instalaciones pequenas es v5, 2 pasos y w384-24k.
- No es compatible con pipelines genericos de Transformers, vLLM, llama.cpp, Ollama ni TGI: requiere el runtime Swift MLX correspondiente.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onsei-Irodori-PDD-MLX-FP16 | No disponible (repo de 4,5 GB) | No disponible | Sin benchmarks publicados | MIT y Apache-2.0 | Hugging Face, requiere MLX |
| dena-ai/Irodori-TTS-v5-Small-PDD-2step | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| dena-ai/Irodori-TTS-v4.1-Small-PDD-2step | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Aratako/Irodori-TTS-v5-Small | No disponible | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- La conversion puede producir un audio distinto al de los modelos originales en FP32.
- Se omiten el audio de referencia y los pesos separados de estilo y prefijo; no hay soporte de etiquetas de entrada, clonacion de voz ni continuacion.
- El paquete no ofrece ninguna garantia de marca de agua en el audio generado.
- Solo soporta japones; no se documenta capacidad multilingue.
- Requiere un runtime Swift MLX especifico: no funciona con Transformers, vLLM ni llama.cpp.
- Riesgo de uso indebido: el autor prohibe clonar o suplantar voces sin consentimiento explicito y el uso para deepfakes, engano o desinformacion.
- Licencia MIT con avisos Apache-2.0 heredados de DACVAE; conviene revisar `LICENSE.txt` para conocer todos los terminos aplicables.
- No se proporcionan garantias sobre los modelos ni sobre las salidas generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raratu/Onsei-Irodori-PDD-MLX-FP16
- Coleccion de modelos destilados de DeNA: https://huggingface.co/collections/dena-ai/irodori-tts-distill
- Irodori-TTS-v4.1-Small (Aratako): https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Irodori-TTS-v5-Small (Aratako): https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- ModernBERT-ja 310M (SB Intuitions): https://huggingface.co/sbintuitions/modernbert-ja-310m
- Semantic-DACVAE-Japanese-32dim-Distilled-Decoder (DeNA): https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Semantic-DACVAE-Japanese-32dim (Aratako): https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- facebook/dacvae-watermarked: https://huggingface.co/facebook/dacvae-watermarked
- Discusion sobre la licencia de DACVAE: https://huggingface.co/facebook/dacvae-watermarked/discussions/1
