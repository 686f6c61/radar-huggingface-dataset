# Profile404/htdemucs-onnx

## Resumen

`Profile404/htdemucs-onnx` es una conversión a formato ONNX del modelo HTDemucs de separación de fuentes musicales, desarrollado originalmente por Meta Platforms (repositorio `facebookresearch/demucs`). El modelo separa una mezcla musical en cuatro pistas: batería, bajo, voz y "otros". La conversión a ONNX procede del proyecto `timcsy/demucs-web-onnx`, y el autor del repositorio (Profile404) indica explícitamente que no ha entrenado ni modificado el modelo, sino que publica una copia sin cambios con empaquetado para su uso en navegador.

El interés de esta ficha radica en que permite ejecutar separación de fuentes de audio completamente en el cliente (navegador o entorno con runtime ONNX), sin enviar audio a servidores externos. El repositorio ocupa 0,2 GB e incluye el archivo `htdemucs_embedded.onnx`. No es un modelo de lenguaje: es un modelo de procesamiento de audio, por lo que las secciones de esta ficha se adaptan a esa categoría.

La relevancia actual es acotada pero concreta: es una opción práctica para aplicaciones web de edición musical o karaoke que requieran privacidad total del audio del usuario y despliegue sin backend. Al no existir métricas publicadas en la información disponible, la evaluación debe basarse en las prestaciones conocidas de HTDemucs en su versión original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Hybrid Transformer Demucs, red neuronal híbrida con componentes Transformer y convolucionales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantizaciones documentadas) |
| Idiomas soportados | no aplica (procesamiento de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (`htdemucs_embedded.onnx`) |
| Tamano del repositorio | 0,2 GB |
| Entrada / salida | Mezcla de audio estéreo → 4 pistas (drums, bass, other, vocals) |

## Arquitectura y entrenamiento

La arquitectura subyacente es HTDemucs (Hybrid Transformer Demucs), presentada por Meta en el artículo de Rouard, Massa y Défossez. Combina capas convolucionales para el modelado local de la señal de audio con bloques de atención tipo Transformer que capturan dependencias de largo alcance en el espectrograma, lo que permite separar fuentes con solapamiento frecuencial. El modelo original se entrena sobre datasets de música etiquetada por pistas (MusDB y datos adicionales), aunque en la información disponible no se detallan el número de horas, la composición exacta del dataset ni si hubo etapas de refinamiento específicas.

El autor del repositorio indica que esta es una copia sin modificar del modelo; no se ha realizado fine-tuning ni destilación. La conversión a ONNX proviene de `timcsy/demucs-web-onnx`, orientada a ejecución en navegador mediante ONNX Runtime Web. No se documentan innovaciones adicionales en esta conversión, como cuantización o poda, más allá del propio cambio de formato.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, voz y otros.
- Procesamiento de audio estéreo (formato habitual de música comercial).
- Ejecución local en navegador mediante ONNX Runtime Web, sin subida de audio a servidores.
- Ejecución en entornos de servidor con runtimes ONNX (ONNX Runtime, etc.).
- No es un modelo de lenguaje: no genera texto, código ni razonamiento.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de visión.

## Casos de uso

- Aplicaciones web de karaoke o extracción de voz: el modelo permite aislar la pista vocal en el navegador, de modo que el usuario obtiene una pista de acompañamiento sin que su audio salga de su dispositivo.
- Edición musical amateur en el navegador: separar batería y bajo para practicar con un instrumento o crear remezclas sin instalar software de escritorio.
- Herramientas de privacidad para audio sensible: al ejecutarse en cliente, es adecuado para demos, maquetas o grabaciones personales que el usuario no quiere subir a la nube.
- Prototipado rápido de pipelines de separación: al estar en ONNX, se integra en backends Python o Node con ONNX Runtime para pruebas de concepto sin dependencias de PyTorch.
- Aplicaciones educativas de procesamiento de audio: permite mostrar en un navegador cómo se descompone una mezcla en sus componentes, con fines didácticos.
- Investigación reproducible sobre separación de fuentes: al ser una conversión sin cambios del modelo original con licencia MIT, sirve como referencia para comparar implementaciones o como base para experimentos de cuantización posterior.
- Integración en herramientas DAW ligeras basadas en web: separar pistas de una sesión antes de aplicar efectos o mezcla, con latencia controlada por el hardware del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas (SDR, SIR, SAR) ni comparaciones con otros modelos. Para evaluar el rendimiento real habría que remitirse a los resultados publicados por Meta para el modelo HTDemucs original en el artículo de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del archivo ONNX (0,2 GB en el repositorio) sugiere un modelo del orden de decenas de millones de parámetros, pero no se especifica.
- GPU recomendadas: no disponible. Al ejecutarse en navegador, el modelo puede correr en CPU (WASM) o en GPU del cliente vía WebGPU/WebGL según el runtime.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el uso en navegador sugiere que el objetivo es hardware de consumo, pero no hay datos de latencia.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (Python/Node/C++), y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp u Ollama, que no aplican a modelos de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto / entrada | Notas |
|---|---|---|---|---|---|
| Profile404/htdemucs-onnx | Separación de fuentes (HTDemucs) | MIT | ONNX | Audio estéreo | Copia sin cambios de HTDemucs, orientada a navegador |
| facebookresearch/demucs (HTDemucs original) | Separación de fuentes | MIT | PyTorch | Audio estéreo | Modelo de referencia de Meta; requiere PyTorch |
| timcsy/demucs-web-onnx | Separación de fuentes | MIT | ONNX | Audio estéreo | Conversión ONNX original de la que deriva este repositorio |
| Spleeter (Deezer) | Separación de fuentes | MIT | TensorFlow | Audio estéreo | Alternativa clásica, separa 2, 4 o 5 pistas; menos precisa que HTDemucs |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de calidad entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, tool calling, idiomas).
- El autor declara explícitamente que no ha entrenado ni modificado el modelo; la responsabilidad técnica recae en Meta (modelo) y en timcsy (conversión ONNX).
- Sin métricas publicadas en el repositorio: no hay evidencia en la información disponible sobre posibles pérdidas de calidad introducidas por la conversión a ONNX.
- El rendimiento en navegador depende del runtime y del hardware del cliente; no se documentan tiempos de inferencia.
- La licencia MIT permite uso comercial, pero se recomienda conservar el texto completo de la licencia y las atribuciones a Meta y a timcsy, tal como indica el autor.
- No se especifica la cuantización ni el tamaño exacto del modelo; el archivo `htdemucs_embedded.onnx` puede tener requisitos de memoria superiores a los sugeridos por el tamaño del repositorio.
- No hay garantía de soporte ni mantenimiento del repositorio (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Profile404/htdemucs-onnx
- Modelo original (Meta): https://github.com/facebookresearch/demucs
- Conversión ONNX de referencia: https://huggingface.co/timcsy/demucs-web-onnx
