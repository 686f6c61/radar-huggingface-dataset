# nero23123/tymbra-scnet

## Resumen

Tymbra-scnet es una exportación a ONNX de SCNet (Sparse Compression Network for Music Source Separation, Tong et al., ICASSP 2024), un modelo de separación de fuentes musicales que divide una mezcla estéreo en cuatro pistas: batería, bajo, otros y voz. Lo publica el usuario nero23123 como artefacto para la aplicación Tymbra, que lo utiliza para separar música en directo. No se ha reentrenado ni modificado: se trata de una conversión del checkpoint original de SCNet entrenado sobre MUSDB18-HQ.

El modelo opera sobre espectrogramas STFT preprocesados externamente. La red recibe un tensor de entrada fijo de 80 frames STFT (n_fft 4096, hop 1024, estéreo a 44,1/48 kHz) con las partes real e imaginaria normalizadas, y devuelve los espectrogramas correspondientes a las cuatro fuentes. La ventana fija de 80 frames condiciona el diseño para streaming en tiempo real, ya que el propio modelo no gestiona el enventanado ni la normalización.

Es relevante porque ofrece una implementación ligera y portable (ONNX) de un modelo de separación de fuentes publicado en ICASSP 2024, utilizable en aplicaciones de audio en vivo sin depender de PyTorch. La licencia del código es MIT, aunque los pesos originales y el dataset de entrenamiento presentan restricciones de uso comercial que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (Sparse Compression Network), red neuronal para separacion de fuentes musicales |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio; ventana fija de 80 frames STFT) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32) |
| Idiomas soportados | no aplica (audio musical) |
| Licencia | MIT para el codigo; pesos originales sin licencia separada; entrenado sobre MUSDB18-HQ (uso de investigacion y no comercial) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SCNet es una red de compresión dispersa diseñada específicamente para separación de fuentes musicales, presentada en ICASSP 2024 por Tong et al. La arquitectura trabaja en el dominio espectral: la entrada es un espectrograma STFT estéreo con partes real e imaginaria (tensor de forma `(1, 4, 2049, 80)` en float32) y la salida son los espectrogramas de las cuatro fuentes (tensor `(1, 16, 2049, 80)`). El preprocesado (STFT/iSTFT, normalización y enventanado) se realiza fuera del modelo, en el código de la aplicación Tymbra.

Los pesos provienen del checkpoint MUSDB18-HQ enlazado en el repositorio oficial de SCNet y no se han reentrenado ni modificado en esta exportación. El dataset MUSDB18-HQ está orientado a investigación y uso no comercial. No se dispone de información sobre el número de tokens o épocas de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento adicionales.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz o 48 kHz con ventana fija de 80 frames STFT.
- Ejecución en streaming en tiempo real mediante ventanas deslizantes (el enventanado y la normalización se gestionan fuera del modelo).
- Inferencia portable mediante ONNX Runtime, sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión o audio más allá de la separación espectral.

## Casos de uso

- Separación en directo para aplicaciones de karaoke o práctica instrumental: el modelo procesa ventanas de 80 frames STFT en streaming, permitiendo extraer la pista de voz o la instrumental en tiempo real con latencia controlada por el tamaño de ventana.
- Producción musical y remezclas: extraer pistas individuales (batería, bajo, voz, otros) de una mezcla estéreo para reutilizarlas en nuevas composiciones o para ajustar niveles por separado.
- Herramientas de práctica para músicos: aislar la pista de bajo o batería de una canción para estudiar o ensayar sobre ella, integrándolo en una app de escritorio o móvil vía ONNX Runtime.
- Limpieza y restauración de audio: separar la voz de una grabación con acompañamiento para aplicar procesado posterior (denoising, ecualización) solo a la pista vocal.
- Investigación en procesamiento de audio: utilizar el modelo como referencia reproducible en experimentos de separación de fuentes, dado que los pesos coinciden con el checkpoint oficial de SCNet.
- Integración en pipelines de DJ o sistemas de mezcla automática: separar fuentes para aplicar efectos o filtros independientes por pista en tiempo real.
- Aplicaciones de accesibilidad: aislar la voz de una mezcla para mejorar la inteligibilidad en entornos con ruido musical de fondo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo es una exportación ONNX en float32 con entrada de 80 frames STFT, lo que sugiere un consumo moderado, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser ONNX, puede ejecutarse en CPU y en GPU con ONNX Runtime, pero no se indican requisitos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la ventana fija de 80 frames está pensada para streaming en vivo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tymbra-scnet (esta ficha) | SCNet ONNX | no disponible | 80 frames STFT | MIT (codigo); pesos sin licencia separada; MUSDB18-HQ no comercial | Hugging Face |
| SCNet original (starrytong/SCNet) | SCNet PyTorch | no disponible | no disponible | MIT (codigo) | GitHub |
| Demucs (Meta) | Red neuronal de separacion | no disponible | no disponible | MIT | GitHub / Hugging Face |
| Spleeter (Deezer) | Red neuronal de separacion | no disponible | no disponible | MIT | GitHub |

## Limitaciones y advertencias

- Los pesos originales de SCNet se publicaron sin licencia separada y se entrenaron sobre MUSDB18-HQ, cuyo uso está restringido a investigación y fines no comerciales; el uso comercial del modelo puede no estar permitido.
- La licencia MIT declarada cubre el código de SCNet, no necesariamente los pesos derivados.
- La ventana fija de 80 frames STFT limita el contexto temporal procesado de una vez; el manejo de audio más largo depende del enventanado externo en la aplicación.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica en sentido estricto a un modelo de separación) ni rendimiento medido en benchmarks.
- El modelo no gestiona STFT/iSTFT, normalización ni enventanado; un uso incorrecto del preprocesado degradará la calidad de la separación.
- El repositorio tiene 0 descargas y 1 like, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- No se especifican requisitos de hardware ni latencias, por lo que el despliegue en producción requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/nero23123/tymbra-scnet
- Repositorio original de SCNet: https://github.com/starrytong/SCNet
- Paper SCNet (ICASSP 2024): no disponible como enlace directo en la información proporcionada
- Dataset MUSDB18-HQ: no disponible como enlace directo en la información proporcionada
- Aplicación Tymbra (referenciada en la model card): no disponible como enlace directo en la información proporcionada
