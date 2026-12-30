# resoajoe/rv1

## Resumen

Resoa-V1 (RV1) v3.0.1 es un códec de vídeo neural de tasa variable continua y limpio de sala ("clean-room"), desarrollado por Joe Cox (resoajoe). Combina una descomposición wavelet de lifting LeGall 5/3 de dos niveles con un decodificador de síntesis de 68.688 parámetros (137 KB en FP16) que opera sobre la banda base H/16, codificación temporal/motriz Low-Delay P estrictamente causal (dt=1, <= 1 slot de DPB), seguridad post-cuántica nativa NIST FIPS-202/203/204 (SHAKE-256, ML-KEM-768 y ML-DSA-65) y un decodificador web en WebGPU Compute y WASM SIMD autónomo.

El proyecto está orientado a la investigación más que a la producción general: según las métricas publicadas por el autor, el códec sigue siendo 3,24× menos eficiente que SVT-AV1 en calidad equivalente (PSNR) y no alcanza tiempo real a 4K (22,7 fps en un M3 Max, 59,11 ms por cuadro en una Jetson AGX Orin física). Su valor diferencial está en la baja huella de memoria del decodificador (63,75 MB en 4K, 16,0× menos que una línea base en espacio de píxeles) y en la integración nativa de cifrado post-cuántico y procedencia criptográfica por cuadro.

El repositorio de Hugging Face tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y fecha de creación el 8 de diciembre de 2026, con actualización el 27 de diciembre de 2026. La etiqueta de idioma no está disponible y la librería declarada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de vídeo neural wavelet-conditioned con descomposición wavelet de lifting LeGall 5/3 de 2 niveles y decodificador de síntesis sobre la banda base H/16 |
| Parametros totales | 68.688 parámetros en el decodificador de síntesis (137 KB en FP16); el checkpoint unificado completo pesa 15 MB, pero no se desglosa el recuento total de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos exportados en float16); no se documentan otros formatos |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint `.pt` (15 MB) y binarios FP16 `.bin` (`rv1_decoder_float16.bin` de 137 KB y `rv1_client_float16.bin` de 3,3 MB) |

## Arquitectura y entrenamiento

RV1 se compone de un codificador, un módulo de movimiento, contexto temporal WF1, un hiperprior y un decodificador de síntesis de 68.688 parámetros. La descomposición wavelet de lifting LeGall 5/3 en dos niveles produce una banda base de resolución H/16 sobre la que actúa el decodificador, lo que explica la reducción de memoria frente a una línea base en espacio de píxeles. La codificación temporal es Low-Delay P estrictamente causal con dt=1 y un máximo de un slot de DPB. El entrenamiento se realizó sobre 378 clips HD/4K estrictamente disjuntos: 350 de HuggingFace FineVideo y 28 de Xiph HD/4K. No se especifica el número de tokens ni el proceso de ajuste, ya que no es un modelo de lenguaje y no se documenta RLHF/DPO.

La innovación técnica más destacable es la integración nativa de primitivas post-cuánticas NIST FIPS-202/203/204: SHAKE-256, ML-KEM-768 y ML-DSA-65. Se incluye además una procedencia criptográfica por cuadro mediante Wet-Paper Syndrome-Trellis con h=7 y un árbol de Merkle de 32 B. El decodificador se implementa en tres entornos: PyTorch en Python, runtime en C++ y un player en navegador con WebGPU Compute y WASM SIMD autónomo. El autor documenta 10 releases en 11 días y 3 ablaciones para mapear la frontera de Pareto de la arquitectura.

## Capacidades

- Compresión y descompresión de vídeo neural con tasa variable continua.
- Codificación temporal Low-Delay P estrictamente causal con un slot de DPB (equivalente a baja latencia).
- Descomposición wavelet LeGall 5/3 de dos niveles con síntesis sobre la banda base H/16.
- Cifrado post-cuántico nativo: ML-KEM-768 (encapsulado de clave), ML-DSA-65 (firma digital) y SHAKE-256 (hash extensible).
- Procedencia criptográfica por cuadro mediante Syndrome-Trellis con h=7 y Merkle de 32 B.
- Decodificación en navegador mediante WebGPU Compute y WASM SIMD autónomo.
- Decodificación en tiempo real a 1080p en un Apple M3 Max (19,37 ms, ~51,6 fps).
- Manejo de resoluciones 4K y 8K con huella de memoria reducida (63,75 MB en 4K, 255 MB en 8K).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multimodales de texto/imagen/audio.

## Casos de uso

- Cifrado de extremo a extremo de vídeo en entornos regulados: el códec incorpora de forma nativa ML-KEM-768, ML-DSA-65 y SHAKE-256, por lo que puede desplegarse en flujos donde se exige resistencia post-cuántica sin añadir una capa criptográfica externa.
- Verificación de procedencia de vídeo: la firma ML-DSA-65 por cuadro junto con el árbol de Merkle de 32 B mediante Syndrome-Trellis permite autenticar 128 de 128 cuadros con BER 0,000 %, útil en cadena de custodia y peritaje digital.
- Decodificación de vídeo en navegador sin plugins: el decodificador WebGPU/WASM autónomo (137 KB en FP16) permite reproducir contenido comprimido en navegadores modernos con aceleración de GPU, adecuado para demos y prototipos.
- Compresión en dispositivos con memoria limitada: los 63,75 MB de pico en 4K y 255 MB en 8K (16,0× menos que una línea base en espacio de píxeles) lo hacen apto para dispositivos embebidos como la Jetson AGX Orin, donde se verificó la paridad PyTorch/TensorRT.
- Investigación sobre códecs neuronales: con 10 releases en 11 días, 3 ablaciones y una frontera de Pareto documentada, el checkpoint unificado de 15 MB sirve como base reproducible para experimentos de compresión neural y wavelet.
- Evaluación de esteganografía y marcas de agua frágiles: la combinación de steganography y Syndrome-Trellis con h=7 permite incrustar y verificar metadatos por cuadro que se pierden ante manipulación del contenido.
- No es adecuado como sustituto directo de H.264/HEVC/AV1 en videollamadas 4K en vivo ni en entornos con ancho de banda restringido, tal y como advierte el propio autor.

## Benchmarks y rendimiento

Los resultados publicados comparan RV1 v3.0 frente a SVT-AV1, VP9, x265 y x264 en 4 clips Xiph 1080p × 32 cuadros, y se complementan con mediciones físicas en una NVIDIA Jetson AGX Orin de 64 GB.

| Métrica | Resultado RV1 v3.0.1 | Referencia / veredicto |
|---|---|---|
| Bits vs. SVT-AV1 (calidad equivalente) | 3,24× PSNR, 2,96× VMAF, 2,34× MS-SSIM | No competitivo en compresión pura (había bajado desde 9,74× en v1.5) |
| Bits vs. x264 (mismo benchmark) | 2,08× PSNR, 1,83× VMAF, 1,59× MS-SSIM | 2,38× vs. x265, 2,50× vs. VP9 |
| Memoria GPU pico del decodificador en FP16 (4K/8K) | 63,75 MB M3 Max, 63,94 MB Orin, 255 MB a 8K | 16,0× menos que la línea base de 1.020 MB en espacio de píxeles |
| Decodificación 4K nativa (M3 Max) | 44,09 ms P, 32,55 ms I; 19,37 ms / 51,6 fps a 1080p | Tiempo real a 1080p, ~22,7 fps a 4K nativa |
| Decodificación 4K nativa (Jetson AGX Orin, v2.1.0) | 59,11 ms TRT, 60,32 ms PyTorch; 29,36 ms a 1080p | Falla frente al límite de 33,33 ms para 4K30; paridad PyTorch/TRT y 24/24 tests |
| Codificador en vivo (Orin física, CUDA) | 76,99 ms 720p P, 133,95 ms 1080p P, 478,34 ms 4K P | No es tiempo real para 4K en vivo; sin codificador ASIC |
| Sobrecarga de cifrado post-cuántico (ML-KEM-768 + SHAKE-256) | -1 B (-0,006 %); 36,31 dB → 11,59 dB con clave errónea | 0 errores de parseo, 0 SplitMix64 |
| Procedencia por cuadro (ML-DSA-65 + Merkle STC de 32 B) | 128/128 verificados, BER 0,000 % | Verificado en Python, C++ y Chrome WebGPU/WASM |

## Requisitos de hardware

- VRAM estimada para inferencia: 63,75 MB pico en FP16 para 4K en Apple M3 Max; 63,94 MB en Jetson AGX Orin; 255 MB para 8K. Son medidas del decodificador, no del codificador.
- GPUs recomendadas: Apple M3 Max (44,09 ms P / 32,55 ms I a 4K), NVIDIA Jetson AGX Orin de 64 GB (59,11 ms TRT / 60,32 ms PyTorch a 4K). No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay medidas publicadas en tarjetas de consumo; el decodificador de 137 KB en FP16 y 63,75 MB de pico en 4K apunta a que sería viable en cualquier GPU reciente, pero no hay datos confirmados.
- Opciones de despliegue: runtime C++ propio, checkpoint PyTorch, TensorRT (Orin, con paridad documentada frente a PyTorch), WebGPU Compute y WASM SIMD en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un códec).
- Latencia y throughput estimados: 1080p a ~51,6 fps y 19,37 ms por cuadro en M3 Max; a 4K ~22,7 fps (44,09 ms P, 32,55 ms I). En Orin, 29,36 ms a 1080p y 60,32 ms a 4K. El codificador en vivo produce 76,99 ms a 720p, 133,95 ms a 1080p y 478,34 ms a 4K en Orin con CUDA.

## Comparativa con modelos similares

| Códec | Tipo | Licencia | Eficiencia vs. RV1 v3.0.1 | Notas |
|---|---|---|---|---|
| SVT-AV1 | Códec hardware/software AV1 | Open source | RV1 consume 3,24× más bits en PSNR y 2,96× en VMAF | Estándar de producción para streaming |
| x265 (HEVC) | Códec software | GPL/BSD (depende de la distribución) | RV1 consume 2,38× más bits | Referencia HEVC |
| VP9 | Códec de vídeo | Open source | RV1 consume 2,50× más bits | Referencia de Google |
| x264 (H.264) | Códec software | GPL | RV1 consume 2,08× más bits en PSNR | Referencia H.264 |

En seguridad, RV1 incorpora ML-KEM-768, ML-DSA-65 y SHAKE-256 de forma nativa, algo que los códecs anteriores no ofrecen; el propio autor recomienda su componente `resoa-sframe` para aplicar esas primitivas sobre H.264/HEVC/AV1 hardware a 4K60 con menos de 1,1 % de presupuesto por cuadro y 0,00 dB de pérdida visual.

## Limitaciones y advertencias

- No es competitivo en compresión pura: consume 3,24× bits frente a SVT-AV1 en calidad PSNR equivalente.
- No alcanza tiempo real a 4K: 22,7 fps en M3 Max y fallo explícito del límite de 33,33 ms para 4K30 en Jetson AGX Orin.
- El codificador en vivo no es tiempo real: 478,34 ms por cuadro a 4K en Orin con CUDA y sin codificador ASIC.
- El autor advierte explícitamente de no usar RV1 como sustituto directo de H.264/HEVC/AV1 hardware en llamadas 4K en vivo o entornos con ancho de banda restringido.
- Repositorio de Hugging Face sin descargas ni likes (0/0) y con tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados íntegramente en el Hub.
- No hay datos de idiomas ni de sesgos porque no es un modelo de lenguaje; el riesgo de alucinación no aplica.
- Sin mediciones publicadas en GPUs de consumo ni de centro de datos (A100, H100, RTX 4090); las cifras de VRAM y latencia son del M3 Max y del Jetson AGX Orin.
- Las métricas de seguridad post-cuántica se verificaron en Python, C++ y Chrome WebGPU/WASM, pero no hay auditoría externa publicada.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto está etiquetado como "research" y no tiene soporte comercial declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoajoe/rv1
- Código, runtime C++, CLI y tests (release v3.0.1): https://github.com/resoajoe/rv1
- Demo en navegador (WebGPU) en Hugging Face Space: https://huggingface.co/spaces/resoajoe/rv1-demo
- Spin-out de cifrado post-cuántico y procedencia: https://github.com/resoajoe/resoa-sframe
- Demo del spin-out: https://huggingface.co/spaces/resoajoe/resoa-sframe-demo
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24963985
- Preprint (PDF): paper/RV1_Paper_Preprint.pdf (dentro del repositorio)
