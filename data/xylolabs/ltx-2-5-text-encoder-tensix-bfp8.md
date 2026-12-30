# Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8

## Resumen

Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8 es un componente cuantizado del modelo Lightricks/LTX-2.5, preparado específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el formato de coma flotante por bloques (block floating point) de TT-NN. No es un modelo generativo completo, sino el codificador de texto junto con las proyecciones de agregación audio/video, los embeddings de tokens y la escala de embeddings del pipeline image-to-video original.

El paquete redistribuye pesos en BFP8/BF16/FP32 (26,13 GB) y un bloque 0 del transformer audio/video de 48 bloques en BFP4/BF16/FP32 (0,77 GB), con scripts de carga y empaquetado para TT-NN 0.81.1. Su relevancia radica en habilitar la inferencia de LTX-2.5 sobre hardware Tenstorrent en lugar de GPU convencionales, aunque el uso está restringido por la licencia comunitaria de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componente de codificador de texto de un transformer audio/video de 48 bloques) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (block floating point, formato bfloat8_b), BFP4 (bfloat4_b), BF16, FP32 |
| Idiomas soportados | No disponible |
| Licencia | ltx-2.x-community-license-agreement (pesos); scripts de carga y empaquetado Apache 2.0 |
| Formato de pesos | Pesos Tensix/TT-NN empaquetados (con manifiesto y verificacion de hashes); tamano del repo 26,9 GB |

## Arquitectura y entrenamiento

El componente corresponde al codificador de texto de LTX-2.5, un modelo image-to-video de Lightricks cuyo transformer audio/video tiene 48 bloques. Xylolabs ha cuantizado este codificador en BFP8 (bfloat8_b) y ha incluido además el bloque 0 del transformer en BFP4, junto con las proyecciones de agregación audio/video, los embeddings de tokens y la escala de embeddings. El formato block floating point de Tenstorrent agrupa valores en bloques con un exponente compartido, lo que reduce el ancho de bits efectivo manteniendo precisión razonable en NPUs Tensix.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización se realizó mediante el repositorio tensix-bfp-gptq de Xylolabs, y el paquete incluye scripts `load_component.py`, `read_manifest` y `pack_component.py` para cargar y empaquetar los tensores en un dispositivo Tensix o simulador. Para el bloque 0 se reporta una comparación numérica frente al bloque original en CPU: PCC de vídeo 0,999890 con error relativo 0,0207988, y PCC de audio 0,999689 con error relativo 0,0254647.

## Capacidades

- Codificación de texto para el pipeline image-to-video de LTX-2.5.
- Proyecciones de agregación audio/video y embeddings de tokens del modelo base.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante TT-NN 0.81.1.
- Cuantización BFP8 para el codificador de texto y BFP4 para el bloque 0 del transformer.
- Verificación de integridad mediante hashes en la carga de tensores.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo propias, al tratarse de un componente cuantizado.

## Casos de uso

- Despliegue de LTX-2.5 en hardware Tenstorrent: el paquete permite ejecutar el codificador de texto y las proyecciones de agregación en NPUs Wormhole o Blackhole, evitando depender de GPU NVIDIA para esa parte del pipeline.
- Evaluación de cuantización BFP8 en producción: los scripts de carga con verificación de hashes y la comparación numérica del bloque 0 permiten medir la degradación introducida por la cuantización antes de adoptarla.
- Investigación en formatos block floating point: el repositorio sirve como referencia práctica para empaquetar tensores en bfloat8_b y bfloat4_b con TT-NN 0.81.1.
- Integración en pipelines image-to-video sobre aceleradores dedicados: el codificador de texto procesa las indicaciones textuales que alimentan al transformer audio/video de 48 bloques.
- Prototipado con simulador Tensix: `pack_component.py` admite ejecución en simulador, útil para validar el empaquetado sin hardware físico.
- Auditoría de licencias en entornos corporativos: el paquete incluye RECIPIENT_NOTICE.md y la política de uso aceptable, facilitando la revisión legal antes de su despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica numérica reportada es la comparación del bloque 0 cuantizado frente al original en CPU:

| Componente | Metrica | Valor |
|---|---|---|
| block0-bfp4 (video) | PCC | 0,999890 |
| block0-bfp4 (video) | Error relativo | 0,0207988 |
| block0-bfp4 (audio) | PCC | 0,999689 |
| block0-bfp4 (audio) | Error relativo | 0,0254647 |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole) con TT-NN 0.81.1.
- Tamano en disco: 26,9 GB para el repositorio completo; 26,13 GB para `text-encoder-bfp8/` y 0,77 GB para `block0-bfp4/`.
- VRAM: no aplica en el sentido convencional; el componente está pensado para memoria de dispositivo Tensix, cuyo tamaño no se detalla en la información disponible.
- GPU consumer: no disponible; el paquete no está preparado para GPU NVIDIA o AMD.
- Despliegue: TT-NN 0.81.1 con los scripts `load_component.py` y `pack_component.py`; también es posible empaquetar en simulador Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8 | Componente cuantizado BFP8/BFP4 para Tensix | No disponible | ltx-2.x-community-license-agreement | Hugging Face, 18 descargas |
| Lightricks/LTX-2.5 | Modelo image-to-video completo original | No disponible | ltx-2.x-community-license-agreement | Hugging Face |
| Xylolabs/LTX-2.5-Tenstorrent-Tensix | Paquete completo para Tensix (incluye este componente) | No disponible | ltx-2.x-community-license-agreement | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un componente, no un modelo autónomo: no genera vídeo por sí solo y requiere el resto del pipeline LTX-2.5.
- Licencia restrictiva: bajo la sección 3.5, una entidad comercial con ingresos anuales de 10.000.000 USD o más (incluidas afiliadas) necesita una licencia de pago de Lightricks antes del uso, salvo para fines no comerciales de la sección 2.2. Es obligatorio leer RECIPIENT_NOTICE.md antes de usar o redistribuir.
- Dependencia de TT-NN 0.81.1 y de hardware Tensix; no hay soporte documentado para GPU convencional.
- La cuantización BFP8/BFP4 introduce error numérico, cuantificado en el bloque 0 con errores relativos de aproximadamente 0,02 en vídeo y 0,025 en audio.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos del componente.
- Xylolabs no tiene relación con Lightricks ni con Tenstorrent; es un proyecto comunitario independiente.
- El número de descargas (18) y likes (0) indica una adopción muy temprana y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Paquete completo Tensix: https://huggingface.co/Xylolabs/LTX-2.5-Tenstorrent-Tensix
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ltx-2.5-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
