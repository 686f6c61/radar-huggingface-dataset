# t4t2k1m/metronitor-htdemucs-coreml

## Resumen

Metronitor htdemucs Core ML es una conversión del modelo Hybrid Transformer Demucs (htdemucs) de Meta, orientada a la separación de fuentes musicales en cuatro pistas (batería, bajo, otros y voz) sobre dispositivos Apple. El autor, t4t2k1m, lo publica como parte de la aplicación Metronitor y distribuye dos artefactos: un paquete Core ML en float16 para iOS 17 y macOS 14 o superior, y una exportación equivalente a ONNX en float32 para Windows mediante ONNX Runtime (CUDA o DirectML).

La particularidad técnica es que el modelo no incluye las transformadas STFT e iSTFT, ya que Core ML no las admite; la aplicación las ejecuta por separado y pasa al modelo el espectrograma de la mezcla como entrada adicional. El modelo procesa segmentos de 7,8 segundos a 44,1 kHz y devuelve tanto el espectrograma de cada pista como su rama temporal, que se combinan para reconstruir las cuatro fuentes.

Es relevante para desarrolladores que necesiten separación de fuentes en el dispositivo (on-device) en el ecosistema Apple o Windows, con licencia MIT y sin dependencia de servicios en la nube. El repositorio ocupa 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (htdemucs), con rama temporal y rama frecuencial; STFT e iSTFT externas al modelo |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 7,8 s por segmento a 44,1 kHz (343.980 muestras) |
| Tipos de cuantización | float16 (Core ML ML Program); float32 (ONNX) |
| Idiomas soportados | no aplica (modelo de audio); no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML ML Program (.mlpackage y .mlmodelc compilado), ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo subyacente es htdemucs de Meta (repositorio facebookresearch/demucs, licencia MIT), una arquitectura híbrida que combina una rama temporal sobre la forma de onda y una rama frecuencial sobre el espectrograma, unidas mediante un transformer. La conversión no altera los pesos: se exporta el mismo modelo a un ML Program de Core ML en float16 y a ONNX en float32. Las transformadas STFT e iSTFT quedan fuera del grafo porque Core ML no las soporta; la aplicación replica el comportamiento de `HTDemucs._spec`, `_magnitude`, `_mask` e `_ispec`.

Las entradas del modelo son `mix` (forma [1, 2, 343980]) y `mag` (forma [1, 4, 2048, 336], el STFT de la mezcla con n_fft 4096, hop 1024 y normalización, con parte real e imaginaria como canales). Las salidas son `spec` (forma [1, 4, 4, 2048, 336], espectrograma de cada pista) y `wave` (forma [1, 4, 2, 343980], rama temporal de cada pista); cada pista se reconstruye como `wave + iSTFT(spec)`. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo ajuste por RLHF o DPO, ya que se trata de una conversión de un modelo preexistente.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz.
- Procesamiento por segmentos de 7,8 segundos a 44,1 kHz, con reconstrucción mediante iSTFT externa.
- Ejecución en CPU de dispositivos Apple mediante Core ML (`MLComputeUnits.cpuOnly`), que es la configuración validada por el autor.
- Exportación ONNX ejecutable en cualquier proveedor de ONNX Runtime: CPU, CUDA y DirectML.
- No incluye generación de texto, razonamiento, código, visión ni tool calling; es un modelo puramente de audio.
- No dispone de modo thinking ni capacidades multilingües.

## Casos de uso

- Aplicaciones de karaoke o práctica musical en iOS y macOS: el modelo separa la voz del resto de la mezcla en el dispositivo, sin enviar audio a servidores, con segmentos de 7,8 s que la app encadena para procesar canciones completas.
- Edición de audio en DAW sobre Windows: la exportación ONNX con proveedor CUDA o DirectML permite integrar la separación de pistas en herramientas de escritorio con aceleración por GPU.
- Creación de pistas de acompañamiento para ensayos: extraer batería, bajo y armonía por separado facilita mezclas personalizadas o la eliminación de un instrumento concreto.
- Remezcla y mashups: obtener stems limpios permite recombinar canciones con control independiente de cada fuente.
- Análisis musical y musicología computacional: los espectrogramas por pista que devuelve el modelo (`spec`) sirven como entrada para análisis de contenido armónico o rítmico.
- Transcripción asistida: aislar la pista de voz o la de bajo antes de pasarlas a un transcriptor o a un detector de notas mejora la relación señal-ruido del pipeline.
- Procesamiento por lotes en servidores con GPU: el ONNX en float32 puede ejecutarse sobre CUDA para separar catálogos de audio sin depender de hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de separación de fuentes. El autor sí reporta métricas de fidelidad frente a las implementaciones de referencia:

| Prueba | Resultado reportado |
|---|---|
| Core ML en CPU (iPhone 17 Pro, 2026-12-01) | 0,35 s por segmento, pico de 657 MB |
| Diferencia de stems Core ML CPU vs. ONNX Runtime | 42-50 dB |
| Diferencia de stems ONNX CPU vs. PyTorch | 84-89 dB |
| Core ML en GPU | resultados incorrectos: suma de stems a 12,9 dB de la mezcla |
| Core ML en Neural Engine | resultados incorrectos por desbordamiento en float16 |

## Requisitos de hardware

- Core ML: ejecución validada en CPU (`MLComputeUnits.cpuOnly`); la GPU y el Neural Engine producen resultados incorrectos según el autor.
- Memoria: pico de 657 MB en CPU durante la inferencia en un iPhone 17 Pro.
- Tamaño del artefacto Core ML compilado: 108.088.096 bytes (aproximadamente 108 MB); el paquete previo a compilar se distribuye por separado.
- ONNX: 174 MB en float32; funciona con cualquier proveedor de ONNX Runtime, incluidos CPU, CUDA y DirectML.
- GPU recomendadas: no se especifican modelos concretos; para ONNX se indica compatibilidad con CUDA y DirectML, sin datos de latencia o throughput en esas configuraciones.
- Despliegue: Core ML en iOS 17 o macOS 14 y posteriores; ONNX Runtime en Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metronitor htdemucs Core ML | htdemucs convertido | 4 (batería, bajo, otros, voz) | Core ML float16, ONNX float32 | MIT | Hugging Face |
| htdemucs original (Meta) | Hybrid Transformer Demucs | 4 | PyTorch | MIT | GitHub facebookresearch/demucs |
| Demucs v3 | Demucs | 4 | PyTorch | MIT | GitHub facebookresearch/demucs |

No se dispone de información sobre otros modelos comparables en formato Core ML u ONNX con datos de rendimiento verificables en la información proporcionada.

## Limitaciones y advertencias

- La GPU y el Neural Engine de Core ML producen resultados incorrectos en esta conversión; debe forzarse la ejecución en CPU.
- El modelo no incluye STFT ni iSTFT; la aplicación debe implementarlas y pasar el espectrograma como entrada, lo que añade complejidad de integración.
- El procesamiento es por segmentos de 7,8 s; la gestión de solapamientos y la reconstrucción de canciones completas corre a cargo de la aplicación.
- El modelo no ha sido validado más allá del hardware reportado (iPhone 17 Pro) y de las pruebas de fidelidad frente a ONNX Runtime y PyTorch.
- Al ser una conversión de htdemucs, hereda los sesgos y errores del modelo original en mezclas con instrumentación atípica o grabaciones de baja calidad; no se documentan sesgos específicos.
- No hay información sobre idiomas ni sobre rendimiento en otros formatos de audio distintos de 44,1 kHz.
- La licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright original de Meta y del autor de la conversión.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t4t2k1m/metronitor-htdemucs-coreml
- Repositorio original de Demucs (Meta): https://github.com/facebookresearch/demucs
