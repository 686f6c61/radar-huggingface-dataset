# PierreMesure/pianissimo-sv-wgsl

## Resumen

Pianissimo Swedish para parakeet.wgsl es una conversion comunitaria del modelo de reconocimiento automatico del habla en sueco KlangAI/pianissimo-sv, empaquetada para ejecutarse en el navegador mediante WebGPU a traves de la libreria parakeet.wgsl. El modelo original pertenece a KlangAI; PierreMesure ha realizado unicamente el reempaquetado de pesos, sin entrenamiento adicional.

La arquitectura es Parakeet TDT (Transducer con estado de tiempo y duracion), un modelo de tipo RNN-T orientado a transcripcion de audio, aqui en una version cuantizada de forma agresiva (indices de paleta de 5 y 6 bits con valores de busqueda FP16) para reducir el tamano del paquete a unos 424 MB. El paquete incluye tokenizador, manifiesto y fragmentos de pesos verificados por digests en el navegador.

Su relevancia actual radica en que permite transcripcion local en navegador con WebGPU sin enviar audio a servidores externos, a traves de un build especifico de parakeet.wgsl que soporte modelos suecos y un adaptador WebGPU con la extension `shader-f16`. El modelo esta disponible bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Transducer con estado de tiempo y duracion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Indices de paleta de 5 bits (172 matrices principales) y 6 bits (24 matrices de salida de atencion), con valores de busqueda FP16 |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Paquete propio de parakeet.wgsl (shards + manifest.json + tokenizador), derivado de pesos BF16 MLX |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 0,4 GB |
| Descarga total (pesos + tokenizador + manifiesto) | 423.729.648 bytes |
| Vocabulario | 8.192 piezas mas token blank y 5 logits de duracion |
| Modelo base | KlangAI/pianissimo-sv-mlx (variante BF16 MLX) |
| Frontend | Ventana y banco de filtros mel procedentes de KlangAI/pianissimo-sv-onnx |

## Arquitectura y entrenamiento

Se trata de un modelo Parakeet con capa de decodificacion TDT, la variante de RNN-T que anade predicciones de duracion por paso para mejorar el alineamiento temporal en transcripcion. No hay detalles publicados en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas internas del modelo original.

La conversion realizada por el autor ha consistido en reordenar los pesos de convolucion y los sesgos recurrentes, convertir el vocabulario de decodificacion y empaquetar los pesos para el runtime FP16 de parakeet.wgsl. Las 172 matrices principales usan indices de paleta de 5 bits y las 24 matrices de salida de atencion usan 6 bits, ambas con valores de busqueda en FP16. No se realizo ningun entrenamiento adicional; el credito del modelo es de KlangAI y la conversion se distribuye bajo la misma licencia CC BY 4.0. La verificacion de integridad se realiza en el navegador mediante digests de manifiesto y de cada fragmento.

## Capacidades

- Reconocimiento automatico del habla en sueco a partir de audio.
- Decodificacion TDT con predicciones de duracion, adecuada para transcripcion con alineamiento temporal.
- Ejecucion local en navegador mediante WebGPU y la libreria parakeet.wgsl.
- Verificacion de integridad de pesos mediante manifiesto y digests en el cliente.
- No dispone de capacidades de generacion de texto, razonamiento, codigo o vision: es exclusivamente un modelo ASR.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.
- Multilingue: solo sueco (sv).

## Casos de uso

- Transcripcion local en aplicaciones web: integrar el modelo en una web que grabe audio del usuario y produzca texto sin enviar datos a un servidor, gracias al runtime WebGPU y al paquete autoverificado.
- Herramientas de accesibilidad en navegador: subtitulado o dictado en sueco para usuarios con discapacidad auditiva o motriz, ejecutando la inferencia en el propio dispositivo.
- Procesamiento de reuniones y notas de voz: transcribir grabaciones en sueco en el cliente antes de enviar solo el texto resultante, reduciendo exposicion de audio sensible.
- Prototipado de productos de voz para el mercado sueco: validar pipelines de ASR en navegador sin infraestructura de GPU en servidor, usando el manifiesto para servir los shards desde un directorio estatico.
- Investigacion en ASR de bajo recurso en sueco: disponer de una referencia comunitaria cuantizada y reproducible para comparar con el modelo MLX/ONNX original de KlangAI.
- Cumplimiento de privacidad en entornos regulados: transcripcion on-device en aplicaciones web donde el audio no puede salir del navegador, aprovechando que el modelo no requiere backend remoto.

## Benchmarks y rendimiento

Evaluacion local realizada por el autor sobre las 759 grabaciones de test de Swedish FLEURS (sv_se):

| Metrica | Valor |
|---|---|
| WER | 6,56 % (1.009 ediciones de palabra sobre 15.390 palabras de referencia) |
| CER | 2,31 % |
| Conjunto de evaluacion | 759 grabaciones de Swedish FLEURS test |
| Normalizacion de scoring | case folding NFC, division por puntuacion y espacios, numeros literales conservados |

Condiciones de la medicion: build experimental de navegador, Chrome 159 sobre Apple M1 con FP16 subgroups; cuatro llamadas que expiraron por timeout se completaron al reintentar. El propio autor indica que la precision en audio de formato largo y en otras GPU puede diferir. Esta evaluacion es independiente de los benchmarks reportados por KlangAI, que no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete de pesos y tokenizador ocupa 423.729.648 bytes (unos 404 MiB), por lo que la huella de memoria deberia ser del orden de unos cientos de MiB, aunque no se documenta la cifra exacta en inferencia.
- GPU recomendadas: no disponible; la unica referencia documentada es Apple M1 con Chrome 159 y soporte de FP16 subgroups.
- Cabe en GPU de consumo: si el adaptador WebGPU expone `shader-f16`; no se enumeran modelos concretos.
- Opciones de despliegue: parakeet.wgsl (build con soporte de modelos suecos, rama whisper-web), servido desde un unico directorio con la URL de `manifest.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito critico: la release 1.1.0 de parakeet.wgsl, solo para ingles, no puede cargar estos pesos.

## Comparativa con modelos similares

| Aspecto | Pianissimo sv WGSL | KlangAI/pianissimo-sv-mlx | KlangAI/pianissimo-sv-onnx |
|---|---|---|---|
| Formato | Paquete parakeet.wgsl FP16 con paletas de 5/6 bits | Pesos BF16 MLX | Pesos ONNX |
| Runtime | Navegador (WebGPU) | MLX | ONNX |
| Idioma | Sueco | Sueco | Sueco |
| Licencia | CC BY 4.0 | CC BY 4.0 | CC BY 4.0 |
| Entrenamiento adicional | No | Modelo original | Modelo original |
| Benchmarks publicados | 6,56 % WER en FLEURS sv (evaluacion del autor) | no disponible | no disponible |

No se dispone de datos publicados de otros modelos ASR en sueco en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un build especifico de parakeet.wgsl con soporte de modelos suecos; la release 1.1.0 solo ingles no puede cargar estos pesos.
- Requiere un adaptador WebGPU con la extension `shader-f16`; sin ella la inferencia no es posible.
- El modelo solo cubre sueco; no soporta otros idiomas.
- La evaluacion de WER (6,56 %) se realizo en un unico entorno (Chrome 159, Apple M1) y el autor advierte que la precision en audio largo y en otras GPU puede variar.
- La cuantizacion con indices de paleta de 5 y 6 bits puede introducir perdida de precision frente al BF16 original; no se publica comparativa directa.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado por KlangAI los sesgos del dataset original se heredan sin cambios.
- Riesgo de alucinacion en ASR: no se documenta comportamiento en audio no verbal o con ruido.
- Uso comercial permitido por CC BY 4.0 con atribucion a KlangAI y a la conversion; obligatorio conservar la licencia y la atribucion.
- Todos los archivos deben servirse desde un mismo directorio y pasar la URL de `manifest.json`; el cliente verifica manifiesto y digests, por lo que un despliegue parcial o con cabeceras incorrectas puede romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreMesure/pianissimo-sv-wgsl
- Modelo base MLX (revision referenciada): https://huggingface.co/KlangAI/pianissimo-sv-mlx/tree/e4c01160a59e3a869ac2af8a55cb2728891da39f
- Modelo original: https://huggingface.co/KlangAI/pianissimo-sv
- Frontend ONNX de KlangAI: https://huggingface.co/KlangAI/pianissimo-sv-onnx/tree/63730c6021234f26b9bbae9a07a04fec39e7a52e
- Runtime parakeet.wgsl (rama whisper-web): https://github.com/PierreMesure/parakeet.wgsl/tree/whisper-web
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset Swedish FLEURS: https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/sv_se
