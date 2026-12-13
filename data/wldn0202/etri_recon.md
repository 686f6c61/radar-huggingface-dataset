# wldn0202/etri_recon

## Resumen

`wldn0202/etri_recon` es un paquete de pesos para un pipeline de restauración de patrimonio cultural en 3D, orientado a un runtime de escritorio sobre Windows/WSL2. No es un modelo único, sino una composición de 41 archivos (31.157.925.674 bytes) organizados en dos ramas: `models/shape/` para restauración de geometría y `models/texture/` para restauración de textura. El autor publica bajo el identificador `wldn0202` y declara explícitamente que no es una distribución oficial de Black Forest Labs ni de Microsoft.

La rama de textura es una modificación de FLUX.1-dev que combina un LoRA multivista UniTEX, un adaptador de restauración y una compuerta de referencia. Esto implica que hereda la licencia FLUX.1 [dev] Non-Commercial License v1.1.1, con obligaciones de atribución, aviso de cambios y revisión/filtrado de salidas. El repositorio se publica con licencia `other` (`component-specific-model-terms`), sin que el autor añada derechos comerciales ni una licencia independiente para los adaptadores entrenados en el marco del proyecto.

El modelo está pensado para reconstruir bienes culturales dañados a partir de imágenes de entrada (pipeline `image-to-3d`), con soporte declarado de coreano e inglés. Su relevancia es acotada: se trata de un artefacto de investigación no comercial, con 0 descargas y 0 likes en el momento de la consulta, y con validación física pendiente en hardware consumer (RTX 3070 de 8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Composición de modelos: rama de forma (`models/shape/`) y rama de textura basada en FLUX.1-dev modificado con LoRA UniTEX multivista, adaptador de restauración y compuerta de referencia |
| Parametros totales | No disponible (el repo declara 41 archivos y 31.157.925.674 bytes, sin desglose por componente) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el perfil experimental `budget8` mantiene precisión sin cambios y hace streaming de pesos entre CPU y GPU) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | `other` / `component-specific-model-terms`; la rama de textura queda sujeta a FLUX.1 [dev] Non-Commercial License v1.1.1 |
| Formato de pesos | Safetensors (tag de Hugging Face), organizados en `models/shape/` y `models/texture/` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de la rama de forma. La rama de textura se documenta como una modificación de FLUX.1-dev a la que se incorporan un LoRA multivista UniTEX, un adaptador de restauración y una compuerta de referencia. El pipeline declarado en Hugging Face es `image-to-3d`, con la librería `diffusers` como dependencia de carga.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor indica que el repositorio no incluye el dataset de entrenamiento ni subidas de usuarios; solo se distribuyen pesos, un banco de muestras de búsqueda de referencia y 10 archivos GLB dañados para pruebas. La instalación se realiza mediante un manifiesto `windows-models-manifest.json` fijado a un commit concreto, con verificación de tamaño y SHA256 por archivo y sin necesidad de token de inicio de sesión.

Como innovación operativa destaca el perfil experimental `budget8` del runtime 2.3.0, que hace streaming de pesos en precisión original entre CPU y GPU para operar con memoria restringida, conservando los ajustes de muestreo y resolución originales. El alcance de las pruebas de memoria restringida y de comparación de salidas se documenta en `runtime/windows/budget8-validation.json`.

## Capacidades

- Restauración de forma 3D: reconstrucción de geometría de bienes culturales dañados a partir de entradas de imagen.
- Restauración de textura: síntesis y reparación de texturas sobre geometría 3D mediante la rama FLUX.1-dev modificada.
- Pipeline image-to-3D: generación de mallas o activos 3D texturizados desde imágenes.
- Procesamiento de activos GLB: el runtime incluye 10 GLB dañados como material de referencia y prueba.
- Búsqueda de referencia: el runtime incorpora un banco de muestras de búsqueda de referencia.
- Multilingüe limitado: coreano e inglés declarados.
- No se declara soporte de tool calling, function calling, agentes, modo thinking, visión general, audio ni matemáticas.

## Casos de uso

- Restauración de escaneos de patrimonio dañados: el pipeline image-to-3D permite reconstruir geometría y textura de piezas con lagunas o deterioro a partir de fotografías, usando las dos ramas del paquete de forma separada.
- Documentación museística no comercial: generación de activos 3D restaurados para catálogos internos, siempre que se respete la cláusula no comercial de FLUX.1 [dev] y se revisen las salidas.
- Investigación en reconstrucción 3D: el repositorio sirve como base reproducible para experimentar con la combinación de LoRA multivista, adaptador de restauración y compuerta de referencia sobre FLUX.1-dev.
- Pruebas de robustez con activos dañados: los 10 GLB incluidos permiten evaluar el comportamiento del runtime ante entradas deterioradas sin necesidad de subir datos propios.
- Despliegue en estaciones de trabajo con memoria limitada: el perfil `budget8` posibilita ejecutar el pipeline en equipos con GPU de 8 GB mediante streaming de pesos, aunque la validación física está pendiente.
- Reproducibilidad de entornos: el manifiesto fijado a commit con verificación SHA256 facilita instalaciones auditables en laboratorios, sin depender de tokens de acceso.
- Docencia y divulgación: demostraciones de restauración digital de patrimonio en entornos académicos, con las restricciones de licencia y la obligación de filtrado de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente referencia pruebas de memoria restringida y comparación de salidas en `runtime/windows/budget8-validation.json`, sin cifras de calidad ni métricas estándar (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El paquete completo ocupa 31,16 GB en disco (67,5 GB de tamaño de repositorio en Hugging Face), por lo que la inferencia en precisión original requiere streaming o memoria muy superior a la de una GPU consumer.
- Perfil `budget8`: diseñado para memoria restringida mediante streaming de pesos entre CPU y GPU, manteniendo precisión y resolución originales.
- GPU recomendadas: no disponibles. El autor declara que las pruebas físicas en RTX 3070 de 8 GB y la aceptación nativa en Windows/WSL2 permanecen sin verificar.
- Cabe en GPU consumer: el perfil `budget8` está pensado para ello, pero sin validación física publicada; no se garantiza su funcionamiento en RTX 3070 de 8 GB.
- Opciones de despliegue: runtime de escritorio propio para Windows/WSL2 (versión 2.3.0), con instalador online y manifiesto fijado a commit. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wldn0202/etri_recon` | Paquete image-to-3D para restauración de patrimonio | No disponible (31,16 GB en 41 archivos) | No disponible | `other` con componente FLUX.1 [dev] non-commercial | Hugging Face, runtime Windows/WSL2 |
| FLUX.1-dev (Black Forest Labs) | Modelo de difusión texto-a-imagen | No disponible en la informacion | No disponible | FLUX.1 [dev] Non-Commercial License v1.1.1 | Hugging Face, difusión amplia |
| UniTEX (LoRA multivista) | Componente de adaptación para textura | No disponible | No disponible | No disponible | Referenciado como componente del paquete |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la rama de textura queda sujeta a FLUX.1 [dev] Non-Commercial License v1.1.1, con ámbito no comercial y no de producción, obligaciones de atribución, aviso de cambios y revisión/filtrado de salidas.
- Sin derechos comerciales adicionales: el autor no concede derechos comerciales ni autorización para publicar datasets, y no declara una licencia independiente para los adaptadores entrenados en el proyecto.
- Validación incompleta: las pruebas físicas en RTX 3070 de 8 GB y la aceptación nativa en Windows/WSL2 no se han realizado según el propio autor.
- Perfil experimental: `budget8` se etiqueta como experimental y su alcance de comparación de salidas está limitado a lo documentado en `budget8-validation.json`.
- Idiomas limitados: solo coreano e inglés declarados; no hay evidencia de soporte para otras lenguas.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo generativo de reconstrucción, las salidas pueden no ser fieles al original y requieren revisión humana.
- Sin benchmarks: no hay métricas publicadas de calidad de reconstrucción, lo que impide evaluar su idoneidad frente a alternativas.
- Dependencia de un runtime propietario: el uso está ligado a un instalador y manifiesto específicos de Windows/WSL2, lo que limita la portabilidad a otros entornos.
- Madurez baja: 0 descargas y 0 likes, sin comunidad ni soporte documentado.
- No es distribución oficial: el autor declara que el repositorio no procede de Black Forest Labs ni de Microsoft.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wldn0202/etri_recon
- Licencia FLUX.1-dev referenciada: https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/3de623fc3c33e44ffbe2bad470d0f45bccf2eb21/LICENSE.md
- Texto de licencia de textura en el repo: https://huggingface.co/wldn0202/etri_recon/blob/main/licenses/texture/FLUX.1-dev-LICENSE-rendered.txt
