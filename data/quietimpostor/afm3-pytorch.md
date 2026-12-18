# QuietImpostor/afm3-pytorch

## Resumen

`QuietImpostor/afm3-pytorch` es un repositorio de pesos en formato PyTorch publicado por el usuario QuietImpostor bajo licencia MIT, etiquetado como `afm3_sparse_moe`, `apple`, `afm`, `mixture-of-experts` y `on-device`. Por las etiquetas y el identificador, se trata de una implementación o conversión de un modelo de la familia AFM (Apple Foundation Models) de tercera generación con arquitectura de mezcla de expertos dispersa (sparse MoE), orientada a inferencia en dispositivo.

El repositorio tiene un perfil muy bajo de adopción (10 descargas y 2 likes en el momento de la consulta) y está sujeto a acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. No se ha publicado información sobre parámetros, longitud de contexto, idiomas ni resultados de benchmarks en la información disponible, por lo que esta ficha se limita a lo verificable y marca explícitamente los huecos.

Su relevancia es limitada pero concreta: es uno de los pocos artefactos públicos etiquetados como AFM3 con MoE dispersa y enfoque on-device, lo que lo convierte en un punto de partida para experimentar con arquitecturas MoE eficientes en hardware de consumo, siempre que se acepte la naturaleza no oficial y poco documentada del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse mixture-of-experts (etiqueta `afm3_sparse_moe`); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch`; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La única información estructural disponible proviene de las etiquetas del repositorio: `afm3_sparse_moe` y `mixture-of-experts`, lo que indica una arquitectura transformer con capas de mezcla de expertos dispersa, presumiblemente con enrutamiento top-k hacia un subconjunto de expertos por token. La etiqueta `on-device` sugiere que el diseño prioriza huella de memoria reducida y latencia baja en dispositivos Apple, aunque no se especifica el mecanismo concreto (por ejemplo, número de expertos, dimensión de los mismos, política de enrutamiento o si se emplea atención lineal o ventana deslizante).

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa, cuantización nativa o kernels específicos. Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva (capacidad implícita en un modelo de lenguaje, no documentada explícitamente).
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión, audio o multimodalidad: no disponible; las etiquetas no indican modalidades adicionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Ejecución on-device: inferida de la etiqueta `on-device`, sin detalles de runtime.

## Casos de uso

- Experimentación con arquitecturas MoE dispersas en investigación: el repositorio permite inspeccionar pesos y estructura de un modelo etiquetado como AFM3 con expertos dispersos, útil para estudiar políticas de enrutamiento o comparar con implementaciones propias en PyTorch.
- Prototipado de inferencia on-device en macOS/iOS: si los pesos son compatibles con Core ML o MPS, podría servir para validar pipelines de despliegue local en Apple Silicon, aunque requeriría conversión y verificación previas.
- Evaluación comparativa de eficiencia memoria/latencia: al ser un MoE disperso, es un candidato para medir cuántos parámetros activos se movilizan por token frente a modelos densos de tamaño similar, siempre que se documente el conteo real de parámetros.
- Base para fine-tuning experimental: la licencia MIT facilita adaptar los pesos a tareas concretas (clasificación, generación de texto corto) en entornos de laboratorio, asumiendo que no hay garantías de calidad.
- Integración en pipelines de investigación de cuantización: serviría como sujeto de pruebas para aplicar PTQ (por ejemplo, GPTQ o AWQ) y medir degradación de perplejidad en un MoE pequeño.
- Reproducción de resultados de la familia AFM: para equipos que quieran replicar o auditar afirmaciones sobre modelos AFM3, este repositorio ofrece un artefacto público (aunque no oficial) que puede compararse con las publicaciones de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del número de parámetros totales y activos, que no se documentan.
- GPU recomendadas: no disponible. Por la etiqueta `on-device` y `apple`, es plausible que el diseño apunte a Apple Silicon (M1/M2/M3/M4) vía MPS o Core ML, pero no se confirma.
- Compatibilidad con GPU de consumo: no verificable sin conocer el tamaño del modelo; si el MoE es pequeño (por debajo de ~7B totales), cabría en RTX 3060/4060 con cuantización de 4 bits, pero es una hipótesis no respaldada por datos.
- Opciones de despliegue: PyTorch nativo es la vía directa; vLLM, llama.cpp, Ollama o TGI requerirían conversión a safetensors/GGUF y soporte explícito de la arquitectura MoE, no documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma familia (AFM3) ni alternativas MoE on-device con datos verificables para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Repositorio no oficial: el autor es un usuario individual (QuietImpostor), no Apple; no hay garantía de que los pesos correspondan a un modelo AFM3 real ni de que la arquitectura declarada en las etiquetas sea exacta.
- Acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la reproducibilidad y la automatización en CI.
- Documentación mínima: no hay model card con detalles de entrenamiento, datos, parámetros ni evaluación; cualquier uso en producción conlleva riesgo alto de comportamiento impredecible.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluación de seguridad, no puede descartarse.
- Sesgos: no disponibles; al desconocerse el dataset de entrenamiento, no es posible auditar sesgos de género, idioma o dominio.
- Idiomas: el campo de idiomas está vacío, por lo que no se garantiza soporte multilingüe ni siquiera en inglés.
- Licencia MIT: permite uso comercial y modificación, pero al no haber sido publicada por el titular original de los derechos (si los pesos derivan de un modelo de Apple), podrían existir restricciones subyacentes no reflejadas en la etiqueta.
- Adopción muy baja (10 descargas, 2 likes): indica ausencia de validación comunitaria; no se recomienda su uso en entornos productivos sin una auditoría exhaustiva de los pesos y del código de carga.

## Enlaces

- Hugging Face: https://huggingface.co/QuietImpostor/afm3-pytorch
