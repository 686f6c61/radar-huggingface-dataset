# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA

## Resumen

LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA es un paquete de inferencia local para Windows que combina pesos GGUF modificados de Qwen4-35B-A3B con un adaptador de inferencia recurrente denominado Strata Loop. Los pesos provienen de la version "abliterated" publicada por SC117, que aplica un transplante de tensores (P3) para reducir el comportamiento de rechazo aprendido del modelo base Qwen/Qwen4-35B-A3B. Encima, el adaptador Strata permite ejecutar las capas centrales del modelo en varios pases (T=1, T=2 y T=3), ademas de decodificacion especulativa con pesos MTP.

El modelo subyacente es un Qwen4 de 35B parametros con arquitectura MoE de 3B parametros activos (A3B), cuantizado en UD-IQ4_XS y distribuido en dos shards GGUF que suman 32,0 GB (29,8 GiB). El autor del repositorio, sebast242, publica tambien un kit de instalacion (ShaetherLm 1.7.0 / Strata 0.2.42) que automatiza la descarga, la verificacion SHA-256 y la configuracion de un servidor local compatible con API OpenAI en `http://127.0.0.1:8194/v1`.

Es relevante porque documenta una via concreta para ejecutar un MoE de 35B en una GPU de consumo de 16 GB (RTX 5070 Ti) con ventana de 134.144 tokens, a costa de velocidad: el autor reporta 150,2 tok/s en modo x1, 82,4 tok/s en x2 y 58,1 tok/s en x3. No obstante, el repositorio de Hugging Face tiene 0 GB de contenido y 0 descargas en el momento de la consulta, por lo que la disponibilidad efectiva de los pesos debe verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con adaptador de inferencia recurrente Strata Loop |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 134.144 tokens (segun benchmarks del autor) |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF, dos shards de 32,0 GB / 29,8 GiB en total) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (UD-IQ4_XS); pesos MTP adicionales para decodificacion especulativa |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Repositorio | 0,0 GB, 0 descargas, 3 likes (a fecha de consulta) |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Sobre el se aplica la modificacion "abliterated" de SC117, que segun la auditoria del propio autor afecta a 78 tensores modificados y 834 sin cambios mediante un transplante de tensores P3 orientado a suprimir la conducta de rechazo aprendida. SC117 reporta un KLD macro de 0,040446 para la cuantizacion UD-IQ4_XS frente a la cuantizacion oficial equivalente; son mediciones del proveedor, no una evaluacion independiente del conjunto Strata Loop.

La capa adicional es Strata Loop: un adaptador de inferencia que reutiliza repetidamente las capas centrales del modelo en tres pases (T=3) por defecto, con modos x2 y x1 nativos alternativos. El kit incorpora pesos MTP actualizados de la revision fijada del modelo para decodificacion especulativa; en el modo x1 nativo el instalador v1.3 fuerza un minimo de `--spec 2`. Con el motor q4-lite 0.1.94, el prefill por capas (layer-major) es automatico para IQ4. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para el modelo base.

## Capacidades

- Generacion de texto con el modelo Qwen4-35B-A3B (ruta solo texto segun la model card).
- Inferencia recurrente configurable: 1, 2 o 3 pases sobre las capas centrales.
- Decodificacion especulativa con pesos MTP (minimo `--spec 2` en x1 nativo).
- Servidor local con API compatible con OpenAI en `http://127.0.0.1:8194/v1`, modelo `qwen4-35b-a3b-aether-abliterated-ud-iq4_xs`.
- Reduccion del comportamiento de rechazo mediante el transplante de tensores P3 de SC117 (no garantizada en todos los casos).
- Contexto largo de hasta 134.144 tokens reportado por el autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; el kit usa la ruta solo texto.

## Casos de uso

- Generacion de texto local en Windows con GPU de consumo: el paquete esta disenado para correr en una RTX 5070 Ti de 16 GB con 32 GB de RAM, gestionando un MoE de 35B cuantizado en IQ4_XS.
- Procesamiento de documentos extensos: la ventana de 134.144 tokens permite analizar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, a costa de mayor uso de RAM (20,8 a 22,7 GiB segun los pases).
- Integracion en herramientas cliente compatibles con API OpenAI: el servidor en `127.0.0.1:8194/v1` permite conectar clientes propios o asistentes como ShaetherLm sin infraestructura adicional.
- Experimentacion con inferencia recurrente: los modos x1, x2 y x3 permiten estudiar la relacion entre profundidad efectiva, calidad y throughput (150,2 / 82,4 / 58,1 tok/s en las cifras del autor).
- Evaluacion de "abliteration" en contexto de investigacion: el repositorio documenta 78 tensores modificados y un KLD de 0,040446, lo que sirve como referencia para estudiar el efecto de la supresion de rechazo sobre la distribucion de salida.
- Asistencia de redaccion o codigo en un entorno aislado de la red: el kit funciona con un directorio local de modelos y un servidor en loopback, adecuado para entornos con restricciones de conexion externa.
- Prototipado con decodificacion especulativa: los pesos MTP incluidos permiten probar configuraciones de drafting frente a generacion autoregresiva convencional.

## Benchmarks y rendimiento

| Modo | Lectura (tok/s) | Generacion (tok/s) | RAM (GiB) |
|---|---:|---:|---:|
| x1 | 935 | 150,2 | 20,8 |
| x2 | 529 | 82,4 | 21,8 |
| x3 | 371 | 58,1 | 22,7 |

Condiciones declaradas: RTX 5070 Ti (16 GB VRAM), 32 GB de RAM, Windows, motor Strata 0.1.89, ventana de contexto de 134.144 tokens y cuantizacion IQ4_XS.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor valida el paquete en una RTX 5070 Ti de 16 GB VRAM, por lo que 16 GB es el requisito practico minimo confirmado.
- RAM del sistema: 32 GB reportados como necesarios; consumo medido entre 20,8 GiB (x1) y 22,7 GiB (x3).
- GPU recomendadas: RTX 5070 Ti validada; se requiere GPU NVIDIA con controlador compatible con CUDA 13.
- Cabe en GPU de consumo: si, en una RTX 5070 Ti de 16 GB segun las pruebas del autor; no hay datos para otras GPU de consumo.
- Almacenamiento: alrededor de 65 GB libres en SSD para una instalacion nueva; los dos shards GGUF ocupan 32,0 GB / 29,8 GiB.
- Opciones de despliegue: Strata 0.2.42 (Control 0.1.94, motor CUDA 13 q4-lite 0.1.94) mediante el kit de Windows v1.3, o el cliente ShaetherLm 1.7.0. El kit expone una API compatible con OpenAI en loopback.
- Latencia y throughput: 150,2 tok/s de generacion en x1, 82,4 tok/s en x2 y 58,1 tok/s en x3; lectura de 935, 529 y 371 tok/s respectivamente.
- Sistema operativo: Windows de 64 bits (el kit es especifico de Windows).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B abliterated + Strata Loop) | 35B totales / 3B activos | 134.144 tokens (segun autor) | 150,2 tok/s en x1 en RTX 5070 Ti | apache-2.0 | Repositorio HF con 0 GB y 0 descargas; kit en GitHub |
| Qwen/Qwen4-35B-A3B (modelo base oficial) | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | apache-2.0 | Publico en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Publico en Hugging Face |

Comparativa de terceros no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0,0 GB y registra 0 descargas: los pesos no parecen estar alojados ahi y deben obtenerse via el kit de GitHub o el repositorio de SC117.
- Las cifras de calidad y el KLD de 0,040446 son mediciones de SC117 (proveedor del transplante), no una evaluacion independiente del conjunto Strata Loop; el propio autor advierte que no establecen que todas las capacidades permanezcan intactas.
- La abliteracion reduce el rechazo de forma no determinista: el autor indica que no garantiza que todas las peticiones eviten el rechazo, y esto conlleva riesgo de producir contenido inapropiado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad, por lo que debe tratarse como no cuantificado.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue ni calidad por idioma.
- El kit es exclusivo de Windows de 64 bits y requiere CUDA 13; no hay ruta documentada para Linux, macOS ni CPU.
- La decodificacion especulativa impone `--spec 2` como minimo en modo x1 nativo; la validacion completa de rendimiento IQ4 en T2 esta pendiente segun el autor.
- La licencia apache-2.0 se declara en el repositorio, pero las condiciones de los pesos modificados y del adaptador Strata no se detallan; conviene revisar la licencia del kit en GitHub antes de uso comercial.
- El espacio requerido (unos 65 GB de SSD) y la RAM (32 GB) limitan el despliegue en equipos de gama media.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fuente de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/a12118c9f9bdc8eb20f02122acd881a3762b2abe
- Kit de Windows v1.3 (release ShaetherLm 1.7.0): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.7.0
- SHA-256 del ZIP del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.7.0/ShaetherLm_Strata_Qwen4-35B-A3B-abliterated-UD-IQ4_XS_LOOPED_Windows_Kit_v1.3.zip.sha
- Guia del kit para Windows: https://github.com/sebast242-creator/Qwen4-35B-A3B-Abliterated-UD-IQ4_XS-for-Strata-on-Windows
- Space de ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
