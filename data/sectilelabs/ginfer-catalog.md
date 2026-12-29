# SectileLabs/ginfer-catalog

## Resumen

GInfer catalog es un repositorio de catálogo publicado por SectileLabs que contiene el archivo `catalog.json`, la lista de paquetes de modelos GInfer que la aplicación GChat ofrece para descarga. No se trata de un modelo de lenguaje en sí, sino de un índice estructurado en JSON que GChat lee directamente desde este repositorio para localizar, verificar e instalar paquetes de modelos.

El catálogo resuelve un problema de distribución y verificación: cada entrada de modelo enumera sus paquetes con la URL de descarga fijada a un commit concreto, el tamaño exacto en bytes y el hash SHA-256 que GChat comprueba tras la descarga. Además, registra el tamaño de paralelismo tensorial (1 o 2 GPU), las arquitecturas de GPU NVIDIA y la memoria mínima por GPU probada, o bien los tipos de procesador (AVX2, AVX-512, AMX) cuando el paquete es de CPU, junto con las capacidades soportadas y los ajustes de lanzamiento validados.

Es relevante para desarrolladores que despliegan modelos mediante el runtime GInfer y el cliente GChat, porque define el contrato de formato (`manifest_version` y `schema_version` ambos igual a 1) y la política de integridad de las descargas. El catálogo se actualizó por última vez el 24 de diciembre de 2026 y no registra descargas ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de catálogo: índice JSON de paquetes de modelos GInfer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sectile-home-use (licencia `other`, definida por SectileLabs) |
| Formato de pesos | JSON (`catalog.json`); no son safetensors ni GGUF |

## Arquitectura y entrenamiento

No aplica entrenamiento ni arquitectura de red neuronal: el artefacto es un archivo JSON de metadatos. Su estructura tiene `manifest_version` y `schema_version` igual a 1, un campo `updated_at` con la fecha de generación y una lista `models` en la que cada entrada contiene una lista `releases`. GChat solo acepta la versión 1 del esquema.

Cada paquete del catálogo incluye el nombre del paquete y la identidad del modelo, la URL de descarga fijada a un commit del repositorio correspondiente de SectileLabs (`.../resolve/<commit>/<file>`), el tamaño exacto en bytes, el SHA-256 del archivo, el tamaño de paralelismo tensorial (1 para una GPU, 2 para dos GPU), el destino de ejecución (arquitecturas NVIDIA y memoria mínima por GPU probada, o bien tipos de procesador AVX2, AVX-512 y AMX para CPU), las capacidades soportadas (por ejemplo, herramientas y visión) y los ajustes de lanzamiento validados que GChat ofrece al cargar el modelo. Los tamaños y hashes del catálogo coinciden con los metadatos del archivo en Hugging Face.

## Capacidades

- Distribución indexada: enumera los paquetes de modelos GInfer disponibles para descarga desde GChat.
- Verificación de integridad: proporciona tamaño en bytes y SHA-256 por paquete para comprobación posterior a la descarga.
- Fijado de versiones: las URL apuntan a un commit concreto, por lo que una descarga corresponde exactamente al archivo listado aunque el repositorio reciba commits nuevos.
- Declaración de topología de ejecución: paralelismo tensorial de 1 o 2 GPU por paquete.
- Declaración de compatibilidad de hardware: arquitecturas NVIDIA y memoria mínima por GPU probada, o tipos de CPU con AVX2, AVX-512 o AMX.
- Declaración de capacidades del modelo: campos que indican soporte de herramientas (tools) y visión según el paquete.
- Ajustes de lanzamiento recomendados: parámetros probados que GChat presenta al usuario al cargar el modelo.

## Casos de uso

- Gestión de descargas en GChat: el cliente lee `catalog.json` para mostrar la lista de modelos y paquetes disponibles, sin que el usuario tenga que abrir el archivo manualmente.
- Verificación de integridad en despliegues automatizados: un pipeline puede comparar el SHA-256 y el tamaño del archivo descargado con los valores del catálogo antes de instalar el paquete.
- Selección de paquete según hardware: consultar el campo de memoria mínima por GPU y las arquitecturas NVIDIA admitidas para elegir la variante adecuada antes de descargar.
- Planificación de paralelismo tensorial: determinar si un paquete requiere 1 o 2 GPU y dimensionar la infraestructura antes de la descarga.
- Elección de destino de ejecución: decidir entre variante de GPU y variante de CPU AVX2, AVX-512 o AMX en función del servidor disponible.
- Filtrado por capacidades: seleccionar modelos que declaren soporte de herramientas o de visión para un caso de uso concreto, por ejemplo agentes con tool calling o análisis de imágenes.
- Reproducibilidad de auditorías: al estar las URL fijadas a commits, una auditoría puede verificar exactamente qué binario se distribuyó en una fecha determinada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible en el repositorio del catálogo. El campo de memoria mínima por GPU de cada paquete está dentro de `catalog.json`, no en la model card.
- GPU: el catálogo registra arquitecturas NVIDIA por paquete y un paralelismo tensorial de 1 o 2 GPU, pero la model card no detalla qué arquitecturas concretas se cubren.
- GPU de consumo: no disponible.
- CPU: existen paquetes para procesadores con AVX2, AVX-512 y AMX.
- Despliegue: los paquetes se ejecutan únicamente en el runtime GInfer y el cliente GChat. No son archivos safetensors ni GGUF, por lo que no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Elemento | GInfer catalog | Repositorios de modelos GInfer individuales | Catálogos equivalentes de otros runtimes |
|---|---|---|---|
| Tipo de artefacto | Índice JSON de paquetes | Paquetes binarios del modelo | No disponible |
| Verificación de integridad | SHA-256 y tamaño por paquete | Metadatos de Hugging Face | No disponible |
| Licencia | sectile-home-use | Licencia propia de cada repositorio | No disponible |
| Compatibilidad | Solo GInfer y GChat | Solo GInfer y GChat | No disponible |

No hay alternativas comparables identificadas en la información disponible.

## Limitaciones y advertencias

- No es un modelo utilizable directamente: sin el runtime GInfer y el cliente GChat el catálogo no tiene función operativa.
- Los paquetes no son safetensors ni GGUF, por lo que no se pueden cargar con herramientas estándar como vLLM, llama.cpp, Ollama o TGI.
- El listado es gratuito solo para uso doméstico y no comercial. Cualquier uso comercial requiere revisar la licencia sectile-home-use.
- Las licencias de los modelos concretos figuran en cada repositorio de modelo, no en este catálogo; hay que comprobarlas por separado.
- GChat solo acepta la versión 1 del esquema; los cambios de esquema incompatibles romperían la carga.
- La model card no especifica los modelos incluidos, sus tamaños, contextos ni idiomas: esa información solo está dentro de `catalog.json`.
- No se han publicado benchmarks ni medidas de latencia o throughput.
- Repositorio con 0 descargas y 1 like: no hay evidencia pública de uso ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SectileLabs/ginfer-catalog
