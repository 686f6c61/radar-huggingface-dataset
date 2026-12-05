# rootonchair/nunchaku-lite-ltx-2.5-distilled

## Resumen

nunchaku-lite-ltx-2.5-distilled es una cuantizacion de 4 bits del transformer de LTX-2.5 distilled (22B), el modelo de generacion de video texto-a-video desarrollado por Lightricks. El autor de la cuantizacion es rootonchair, que publica los pesos adaptados a su runtime nunchaku-lite para su uso con la libreria Diffusers. El repositorio contiene unicamente el transformer cuantizado; el codificador de texto, los VAE, el vocoder y el decodificador de difusion se toman del modelo base en bf16.

El modelo resuelve el problema del coste de memoria y latencia de la inferencia de LTX-2.5 en bf16: reduce el transformer de 39,1 GiB a 10,6-11,2 GiB segun el formato, y baja el pico de VRAM de 76,8 GB a unos 52 GB. Ofrece dos variantes: NVFP4 con rama de bajo rango de rango 32 para GPUs Blackwell (RTX PRO 6000, RTX 50xx) e INT4 con rotacion Hadamard de entrada para el resto de GPUs CUDA (A100 y similares).

Es relevante porque, segun las mediciones del autor, es la opcion mas rapida frente a los checkpoints cuantizados oficiales de Lightricks (INT8 y NVFP4), con un paso de transformer 1,83x mas rapido que bf16 en Blackwell, y ademas la de menor tamano y menor consumo de VRAM. El precio es una menor fidelidad respecto a bf16 en PSNR/SSIM que la variante INT8 de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto-a-video (LTX-2.5 distilled), cuantizado a 4 bits con rama de bajo rango |
| Parametros totales | 22B (modelo base LTX-2.5 distilled) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos 4 bits + rama de bajo rango r32) e INT4 (pesos 4 bits + rama de bajo rango r32 + rotacion Hadamard de entrada) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (otra, con restricciones comerciales) |
| Formato de pesos | safetensors (dos ficheros: `svdq-fp4_r32-ltx-2.5-distilled.safetensors` de 11,2 GiB e `svdq-int4_r32-ltx-2.5-distilled.safetensors` de 10,6 GiB) |

## Arquitectura y entrenamiento

El modelo base LTX-2.5 distilled es un transformer de difusion para generacion de video a partir de texto, con 22B parametros en el transformer. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Lightricks/LTX-2.5 y no se incluyen en la informacion proporcionada.

La innovacion tecnica de esta version es la cuantizacion SVDQuant: los pesos del transformer se representan en 4 bits (NVFP4 o INT4) y los valores atipicos que la cuantizacion de 4 bits representa mal se trasladan a una rama de bajo rango en bf16 de rango 32. La variante INT4 anade ademas una rotacion Hadamard en la entrada para reducir la magnitud de los valores atipicos. El pipeline incluye kernels propios de decodificacion de difusion en nunchaku-lite, y permite decodificacion sin mosaico (untiled) que reduce el tiempo de decodificacion de 3,24 s a 1,84 s. Las mediciones del autor se realizaron con torch 2.11 (CUDA 12.8) y transformers 5.17 en noviembre de 2026.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio, en el pipeline de Diffusers.
- Generacion con pocos pasos: el modelo distilled funciona con 8 pasos de difusion.
- Salida de video a resoluciones como 768x512 y 121 fotogramas en las pruebas del autor.
- Carga en Diffusers mediante la clase `LTX2VideoTransformer3DModel` con una llamada a `patch_transformer`.
- Compatibilidad con los kernels de decodificacion de difusion de nunchaku-lite, incluida la decodificacion sin mosaico.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de video generativo en GPUs de consumo o de gama profesional: la variante NVFP4 cabe en una RTX PRO 6000 con 52,6 GB de pico de VRAM y genera un clip en 8,0 s, lo que permite iterar sobre prompts sin esperas largas.
- Produccion de clips cortos para redes sociales: con 768x512 y 121 fotogramas por clip y 8 pasos distilled, el modelo genera video con audio en menos de 10 s en Blackwell, adecuado para generar variantes de un mismo concepto.
- Investigacion en cuantizacion de modelos de difusion: los dos ficheros permiten comparar NVFP4 frente a INT4 y frente a los checkpoints oficiales de Lightricks con las mismas semillas y prompts, midiendo PSNR y SSIM frente a bf16.
- Despliegue en infraestructura con A100: la variante INT4 es la unica opcion mas rapida que bf16 en A100 (15,3 s por clip frente a 18,5 s) y reduce el pico de VRAM a 52,1 GB, lo que permite ejecutar el pipeline en una sola GPU de 80 GB.
- Integracion en pipelines de Diffusers: al cargarse con `LTX2VideoTransformer3DModel` y `patch_transformer`, se puede incorporar en flujos de Python existentes sin depender de ComfyUI.
- Generacion de material de previsualizacion (previz) para cine y animacion: la velocidad de generacion permite producir borradores de escenas con audio antes de pasar a renderizado de mayor calidad con el modelo bf16.
- Benchmarking de kernels de decodificacion: la opcion de decodificacion sin mosaico de nunchaku-lite reduce el tiempo de decodificacion de 3,24 s a 1,84 s, util para evaluar el impacto del decodificador en la latencia total.

## Benchmarks y rendimiento

Las mediciones del autor comparan cada transformer con el resultado en bf16 para la misma GPU y semilla, con 6 prompts, 768x512, 121 fotogramas y 8 pasos distilled.

Blackwell (RTX PRO 6000):

| Transformer | Tamano | Tiempo por paso | s/clip | VRAM pico | PSNR vs bf16 | SSIM |
|---|---|---|---|---|---|---|
| bf16 | 39,1 GiB | 870 ms | 10,9 | 76,8 GB | - | - |
| NVFP4 r32 (este repo) | 11,2 GiB | 475 ms | 8,0 | 52,6 GB | 21,12 dB | 0,722 |
| Lightricks INT8 | 20,0 GiB | 658 ms | 9,2 | 57,7 GB | 26,09 dB | 0,864 |
| Lightricks NVFP4 | 17,4 GiB | 786 ms | 10,2 | 55,2 GB | 18,86 dB | 0,671 |

Otras GPUs (A100 80GB):

| Transformer | Tamano | s/clip | VRAM pico | PSNR vs bf16 | SSIM |
|---|---|---|---|---|---|
| bf16 | 39,1 GiB | 18,5 | 76,8 GB | - | - |
| INT4 r32 + rotacion (este repo) | 10,6 GiB | 15,3 | 52,1 GB | 17,15 dB | 0,659 |
| Lightricks INT8 | 20,0 GiB | 20,7 | 57,7 GB | 21,67 dB | 0,792 |

Con decodificacion sin mosaico, un clip completo NVFP4 tarda 6,2 s (55,2 GB de pico) y uno bf16 9,4 s en la RTX PRO 6000, con un PSNR frente a bf16 aproximadamente 0,2 dB distinto de los valores con mosaico.

## Requisitos de hardware

- VRAM estimada para inferencia: 52,6 GB de pico con NVFP4 en Blackwell y 52,1 GB con INT4 en A100, incluyendo el resto del pipeline (codificador de texto, VAE, vocoder y decodificador de difusion en bf16).
- GPU recomendadas: RTX PRO 6000 y RTX 50xx para el fichero NVFP4; A100 80GB y otras GPUs CUDA para el fichero INT4. Los ficheros NVFP4, tanto los de este repositorio como los de Lightricks, solo funcionan en Blackwell.
- No cabe en GPUs de consumo con menos de 52 GB de VRAM en la configuracion medida; el autor no documenta configuraciones con menos memoria.
- Opciones de despliegue: Diffusers con el runtime nunchaku-lite, y ComfyUI para los ficheros en formato de Lightricks (los de este repositorio estan pensados para Diffusers). Existe una variante en el layout nativo de Lightricks en rootonchair/nunchaku-lite-ltx-2.5-distilled-native.
- Latencia y throughput medidos: 8,0 s por clip con NVFP4 y 15,3 s por clip con INT4; con decodificacion sin mosaico, 6,2 s por clip NVFP4 en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | s/clip (Blackwell) | PSNR vs bf16 | Licencia |
|---|---|---|---|---|---|---|
| nunchaku-lite-lite LTX-2.5 distilled NVFP4 r32 (este repo) | 22B | NVFP4 + r32 | 11,2 GiB | 8,0 | 21,12 dB | ltx-2.x-community |
| nunchaku-lite LTX-2.5 distilled INT4 r32 (este repo) | 22B | INT4 + r32 + rotacion | 10,6 GiB | no disponible en Blackwell; 15,3 s en A100 | 17,15 dB (A100) | ltx-2.x-community |
| Lightricks LTX-2.5 INT8 | 22B | INT8 | 20,0 GiB | 9,2 | 26,09 dB | ltx-2.x-community |
| Lightricks LTX-2.5 NVFP4 | 22B | NVFP4 | 17,4 GiB | 10,2 | 18,86 dB | ltx-2.x-community |
| LTX-2.5 bf16 (referencia) | 22B | bf16 | 39,1 GiB | 10,9 | - | ltx-2.x-community |

## Limitaciones y advertencias

- La licencia ltx-2.x-community-license-agreement impone restricciones: las empresas con ingresos anuales de 10 millones de dolares o mas necesitan una licencia de pago de Lightricks (licensing@ltx.io), salvo para uso no comercial. El uso esta sujeto a la Seccion 4 y al Anexo A de la licencia, incluida la politica de uso aceptable.
- La fidelidad frente a bf16 es menor que la del checkpoint INT8 de Lightricks (21,12 dB frente a 26,09 dB en Blackwell; 17,15 dB frente a 21,67 dB en A100). Un PSNR mas bajo indica mayor diferencia respecto a bf16 para la misma semilla, no necesariamente peor calidad visual.
- El repositorio solo contiene el transformer; es necesario descargar el codificador de texto, los VAE, el vocoder y el decodificador de difusion del modelo base en bf16, lo que incrementa los requisitos de memoria y almacenamiento.
- Los ficheros NVFP4 solo funcionan en GPUs Blackwell; en el resto de GPUs CUDA hay que usar el fichero INT4.
- El modelo es de generacion de video, no de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- No se dispone de informacion sobre sesgos, alucinaciones, cobertura idiomatica ni limitaciones de contexto en la informacion proporcionada.
- Los benchmarks del autor son mediciones propias con 6 prompts y una configuracion concreta (torch 2.11, CUDA 12.8, transformers 5.17, noviembre de 2026); los resultados pueden variar en otros entornos, y los ficheros de Lightricks pueden comportarse de forma distinta dentro de ComfyUI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled
- Variante en layout nativo de Lightricks: https://huggingface.co/rootonchair/nunchaku-lite-ltx-2.5-distilled-native
- Runtime nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Politica de uso aceptable de Lightricks: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
