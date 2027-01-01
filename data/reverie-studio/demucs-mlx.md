# reverie-studio/demucs-mlx

## Resumen

`reverie-studio/demucs-mlx` es un espejo (mirror) sin modificaciones del modelo `ssmall256/demucs-mlx`, que a su vez es la conversion a formato MLX del checkpoint oficial `htdemucs_ft` (Hybrid Transformer Demucs, variante fine-tuned) de Meta AI Research. El modelo realiza separacion de fuentes musicales (music source separation) en cuatro pistas: bateria (drums), bajo (bass), otros (other) y voz (vocals), a partir de una mezcla de audio.

El objetivo de este repositorio es proporcionar a la aplicacion de Reverie Studio una copia estable de los dos ficheros de pesos e inferencia necesarios para `demucs-mlx` o `demucs-mlx-swift` (disposicion de cache de dos ficheros), sin requerir una cuenta de Hugging Face. Los ficheros son identicos a los de origen (mismos tamanos y SHA-256). El repo ocupa aproximadamente 0,7 GB.

Es relevante para desarrolladores que trabajen en Apple Silicon y necesiten ejecutar separacion de fuentes localmente con el framework MLX, evitando dependencias de PyTorch y aprovechando la aceleracion nativa de las GPU y Neural Engine de Apple. No se ha modificado ni reentrenado el modelo respecto a su origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (htdemucs_ft): U-Net con capas transformer en el cuello, codificador/decodificador hibrido en dominio de forma de onda y dominio espectral |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos MLX en safetensors) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es la variante fine-tuned de Hybrid Transformer Demucs (`htdemucs_ft`) desarrollada por Alexandre Defossez y colaboradores en Meta AI Research. La arquitectura combina un codificador/decodificador de tipo U-Net que opera sobre la forma de onda y sobre la representacion tiempo-frecuencia, con bloques Transformer en el cuello de la red para modelar dependencias de largo alcance en la mezcla. Produce cuatro fuentes separadas simultaneamente: drums, bass, other y vocals.

Estos pesos concretos son la conversion de `ssmall256` del checkpoint oficial de Meta a safetensors MLX mediante la libreria `demucs-mlx`. El repositorio `reverie-studio/demucs-mlx` no introduce cambios adicionales: es un espejo de dos ficheros con los mismos tamanos y checksums SHA-256 que el original. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens equivalentes, el numero de horas de audio ni el uso de tecnicas de alineacion o refinamiento posteriores.

## Capacidades

- Separacion de fuentes musicales en cuatro pistas: drums, bass, other y vocals.
- Procesamiento de audio de entrada (audio-to-audio) mediante pipeline de MLX.
- Ejecucion local en Apple Silicon aprovechando el backend MLX (GPU y Neural Engine).
- Compatible con las librerias `demucs-mlx` y `demucs-mlx-swift` con la disposicion de cache de dos ficheros.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues de texto.
- Modelo independiente del idioma (procesa audio, no texto).

## Casos de uso

- Produccion musical y remezclas: obtener stems separados de una mezcla para editar bateria, bajo, voz u otros instrumentos de forma individual antes de remezclar o masterizar.
- Karaoke y aislamiento de voz: extraer la pista de vocales y la pista "other" para generar versiones instrumentales oa capela sin herramientas en la nube.
- Aplicaciones de escritorio en macOS: integrar la separacion de fuentes en una app nativa de Apple Silicon usando `demucs-mlx-swift`, sin cuenta ni descargas manuales gracias a este espejo estable.
- Muestreo y bancos de sonido: extraer bateria y bajo limpios de grabaciones para construir librerias de samples o entrenar otros modelos de audio.
- Analisis y transcripcion asistida: aislar la pista vocal antes de pasar por un sistema de reconocimiento automatico del habla o de transcripcion musical.
- Restauracion y postproduccion de audio: separar fuentes para aplicar procesado selectivo (ecualizacion, reduccion de ruido, reverb) solo a una pista concreta sin afectar al resto.
- Educacion y experimentacion en audio: ejecutar el modelo localmente para estudiar tecnicas de separacion de fuentes en MLX sin depender de grandes infraestructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa aproximadamente 0,7 GB de pesos, por lo que el consumo de memoria se mantiene en el rango de unos pocos GB durante la inferencia. No se proporcionan cifras exactas.
- GPU recomendadas: Apple Silicon (serie M1, M2, M3, M4) mediante MLX. No es compatible con GPUs NVIDIA o AMD en este formato sin conversion a otro backend (la conversion a MLX esta pensada para hardware de Apple).
- Cabe en hardware de consumidor Apple Silicon, que es su destino principal; no se dispone de datos concretos por modelo de chip.
- Opciones de despliegue: libreria `demucs-mlx` o `demucs-mlx-swift` (disposicion de cache de dos ficheros); el modelo original puede ejecutarse con el stack oficial de Demucs en PyTorch en otras plataformas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reverie-studio/demucs-mlx (espejo de htdemucs_ft) | no disponible | no aplica (audio) | no disponible | MIT | Hugging Face, MLX (Apple Silicon) |
| ssmall256/demucs-mlx (origen de la conversion) | no disponible | no aplica (audio) | no disponible | MIT | Hugging Face, MLX |
| htdemucs_ft oficial de Meta (Demucs) | no disponible | no aplica (audio) | no disponible | MIT | GitHub de Demucs / Facebook Research |

El modelo es funcionalmente equivalente a la conversion de `ssmall256`, diferenciandose solo en el alojamiento. Frente al checkpoint oficial de Meta, cambia el formato (MLX safetensors en lugar de PyTorch) y la libreria de ejecucion.

## Limitaciones y advertencias

- Alucinacion: no es aplicable en el sentido de texto, pero la separacion de fuentes puede introducir artefactos o "sangrado" de una pista en otra segun la mezcla de entrada.
- Sesgos: no disponible; no se documentan sesgos especificos ni evaluaciones por genero, tipo de musica o calidad de grabacion.
- Idioma/contexto: modelo de audio; la calidad de separacion puede degradarse con mezclas muy densas, grabaciones de baja calidad o instrumentos fuera del dominio habitual de entrenamiento.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y copia de la licencia. Debe conservarse el fichero LICENSE incluido.
- Es un espejo no modificado: cualquier correccion o cambio debe obtenerse del repositorio upstream (`ssmall256/demucs-mlx`) o del proyecto Demucs.
- Sin garantia de mantenimiento por parte de Reverie Studio; los enlaces, checksums y compatibilidad dependen de los proyectos `demucs-mlx` y `demucs-mlx-swift`.
- Limitado a hardware Apple Silicon si se usa en el formato MLX nativo; para otras plataformas es necesario convertirlo o usar el checkpoint original de Demucs.
- No tiene capacidades de texto, razonamiento ni tool calling; no debe usarse fuera de su proposito de separacion de audio.

## Enlaces

- Hugging Face: https://huggingface.co/reverie-studio/demucs-mlx
- Repositorio upstream (conversion MLX): https://huggingface.co/ssmall256/demucs-mlx
- Libreria demucs-mlx: https://github.com/ssmall256/demucs-mlx
- Proyecto Demucs (Meta AI Research): https://github.com/facebookresearch/demucs
- Model card original incluida en el repo: ORIGINAL_README.md
- Checksums de los ficheros: SHA256SUMS
- Licencia: LICENSE
