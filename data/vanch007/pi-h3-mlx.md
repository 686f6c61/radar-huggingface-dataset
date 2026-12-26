# vanch007/pi-H3-MLX

## Resumen
`vanch007/pi-H3-MLX` es la conversion a MLX de pi-H3, una version de pocos pasos del modelo generativo de video MiniMax H3. El modelo base procede de MiniMaxAI y los adaptadores de destilacion de Lakonik/pi-H3; la conversion la mantiene vanch007. Su objetivo es ejecutar de forma nativa en Apple Silicon los modos text-to-video, image-to-video y first+last-frame-to-video, este ultimo con audio sincronizado, generando video en cuatro pasos de denoising.

El repositorio tiene 81,1 GB y contiene el transformer H3 podado con el adaptador DWD de cuatro pasos y el de dos pasos fusionados en bfloat16, el codificador de texto Qwen3-VL de 51 capas cuantizado a 8 bits, los VAE de video y audio y el tokenizer. Requiere un Mac con chip de Apple y al menos 96 GB de memoria unificada, idealmente 128 GB.

Es relevante para desarrolladores que quieran evaluar generacion local de video con audio en hardware de Apple: permite un resultado final de cuatro pasos o un borrador rapido de dos pasos sin salir del ecosistema MLX. La licencia comunitaria de MiniMax H3 impone restricciones geograficas y de uso que conviene revisar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (H3) con adaptador DWD de destilacion (2/4 pasos), codificador de texto Qwen3-VL de 51 capas y VAE de video y audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codificador de texto en 8 bits; transformer y cabezal DWD en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento
El modelo es una variante destilada de MiniMax H3 que usa adaptadores DWD (few-step) para reducir la generacion a cuatro o dos pasos de denoising. El repositorio incluye un transformer H3 podado con cada adaptador fusionado y un cabezal DWD de pixeles. El codificador de texto es Qwen3-VL de 51 capas cuantizado a 8 bits, y la generacion de audio se apoya en un VAE de audio; el VAE de video se usa por su codificador para los keyframes de entrada.

No se detallan el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni fases de RLHF o DPO. Si se indica que Lakonik/pi-H3 aporta los adaptadores de destilacion de pocos pasos por Hansheng Chen et al., y que la conversion a MLX mantiene el codificador de texto en 8 bits para reducir el uso de memoria.

## Capacidades
- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de una imagen (image-to-video).
- Generacion de video a partir de primera y ultima imagen (first+last-frame-to-video).
- Generacion con audio sincronizado (text-to-audio-video e image-to-audio-video).
- Generacion en cuatro pasos para resultados finales y en dos pasos para borradores rapidos.
- Ejecucion nativa en Apple Silicon mediante MLX, con kernel Metal de atencion dispersa Sol.
- No se documentan tool calling, capacidades de agente, razonamiento de multiples pasos ni soporte multilingue especifico.

## Casos de uso
- Prototipado local de video con audio en Mac: generar clips cortos a partir de texto o imagen con el comando de generacion y revisar resultados en el propio equipo, sin depender de servicios en la nube.
- Borradores rapidos de escenas: usar el modo de dos pasos con `--steps 2` para iterar sobre guiones o storyboards y reservar el modo de cuatro pasos para la version final.
- Animacion de una imagen fija: convertir una imagen de entrada en clip animado mediante image-to-video, por ejemplo para pruebas de conceptos visuales o contenidos cortos.
- Transiciones controladas: usar first+last-frame-to-video para interpolar entre dos fotogramas clave, util en pruebas de montaje.
- Generacion de contenido con sonido: producir clips con audio sincronizado para redes sociales o maquetas de anuncios cuando se disponga de metraje breve.
- Evaluacion de tecnologia de video generativo en hardware Apple: medir tiempos de denoising y consumo de memoria en M3 Max y equipos posteriores para decidir si encaja en un flujo de trabajo local.
- Investigacion sobre difusion de pocos pasos: comparar calidad y velocidad entre cuatro y dos pasos en escenas con personas y sin personas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es operativo: en un M3 Max con GPU de 40 nucleos, un clip de 5 segundos a 512x896 con cuatro pasos se denoisa en unos 5 minutos usando el kernel Metal de atencion dispersa Sol (17-24 % de bloques exactos).

## Requisos de hardware
- Memoria unificada: al menos 96 GB en Mac con chip de Apple; 128 GB recomendados.
- Repositorio completo: 81,1 GB; el transformer de una sola variante ocupa 39 GB, el codificador de texto 27 GB, el VAE de video 9,7 GB y el VAE de audio 0,6 GB.
- GPU recomendadas: equipos Apple Silicon de gama alta; el autor reporta pruebas en M3 Max de 40 nucleos.
- No cabe en GPU de consumo tradicional ni en CUDA sin reconversion; es exclusivo de Apple Silicon con MLX.
- Despliegue: MLX con el codigo del repositorio `vanch007/pi-H3-MLX`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 5 minutos por clip de 5 segundos a 512x896 en cuatro pasos en M3 Max; el modo de dos pasos es cerca de dos veces mas rapido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/pi-H3-MLX | Video con audio en few-step, MLX | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, Apple Silicon |
| Lakonik/pi-H3 | Modelo base con adaptadores DWD | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| MiniMaxAI/MiniMax-H3 | Modelo base de video | no disponible | no disponible | MiniMax H3 Community License Agreement | Hugging Face |

No se dispone de mas datos para comparar parametros, contexto o rendimiento con alternativas de otros proveedores.

## Limitaciones y advertencias
- La licencia MiniMax H3 Community License Agreement excluye de su concesion la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos; revisar antes de cualquier uso, especialmente comercial.
- Incluye Politica de Uso Aceptable (Anexo A) y restricciones de la Seccion V aplicables a todo destinatario.
- Requisitos de memoria elevados: no funciona en Mac con menos de 96 GB de memoria unificada.
- El modo de dos pasos es solo para borradores y escenas no humanas; el autor recomienda cuatro pasos para resultados finales, especialmente con personas.
- Exclusivo de Apple Silicon; no hay versiones CUDA documentadas.
- El VAE de video solo usa el codificador para keyframes; no se documenta decodificacion inversa.
- No se documentan idiomas soportados ni sesgos conocidos; riesgo de alucinacion en el sentido generativo (contenido no fiel al prompt) no cuantificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte de la comunidad no verificado.

## Enlaces
- Hugging Face: https://huggingface.co/vanch007/pi-H3-MLX
- Codigo y uso: https://github.com/vanch007/pi-H3-MLX
- Modelo base Lakonik/pi-H3: https://huggingface.co/Lakonik/pi-H3
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- X del autor: https://x.com/vanchYe
