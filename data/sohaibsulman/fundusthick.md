# sohaibsulman/fundusthick

## Resumen
FundusThick es un conjunto de pesos entrenados para estimar el grosor retiniano y detectar edema macular diabetico (DME) a partir de imagenes de fondo de ojo en infrarrojo cercano, utilizando supervision derivada de tomografia de coherencia optica (OCT). Lo desarrolla sohaibsulman y se publica como complemento del repositorio de codigo github.com/Sohaibsul/fundusthick, que contiene scripts de entrenamiento, evaluacion y el codigo fuente del articulo asociado. El modelo no es un modelo de lenguaje: es una red neuronal de vision especializada en imagen medica oftalmologica.

El repositorio de Hugging Face contiene unicamente los pesos (3,9 GB), sin estados de optimizador ni scheduler, pero conservando las claves de nivel superior de cada checkpoint para que los scripts del repositorio carguen los ficheros sin modificaciones. La distribucion incluye 40 checkpoints que corresponden a la combinacion de fuente de tokens (ebr, ebrtok, ebrtok_zs), semilla (base, s1, s2) y fold (0 a 4); FundusThick promedia las 15 redes de un mismo fold en inferencia. La relevancia actual radica en el enfoque de supervision cruzada: aprender a predecir grosor retiniano y DME desde fondo de ojo en infrarrojo cercano, una modalidad mas accesible que el OCT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de vision para imagen medica; detalles en el repositorio de codigo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` en precision original) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | other (ver terminos en el repositorio) |
| Formato de pesos | PyTorch `.pt` (checkpoints cargables con `torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna de la red, los parametros por checkpoint ni el numero de tokens o imagenes de entrenamiento. La informacion disponible indica que se trata de una red de vision disenada para una tarea de regresion y clasificacion sobre imagenes de fondo de ojo en infrarrojo cercano, supervisada con medidas de grosor retiniano y etiquetas de DME derivadas de OCT. El entrenamiento sigue un esquema de validacion cruzada de 5 folds (fold0 a fold4) repetido con tres semillas (base, s1, s2), y cada fold agrupa 15 redes que se promedian en la inferencia final, lo que sugiere un ensemble interno por fold para reducir varianza.

Los checkpoints se organizan por "token source" (ebr, ebrtok, ebrtok_zs), lo que apunta a variantes en la fuente de tokens o representaciones utilizadas durante el entrenamiento. No se especifican en la informacion disponible detalles sobre funciones de perdida, aumentos de datos, regimen de RLHF/DPO (no aplica a vision) ni innovaciones tecnicas concretas como atencion lineal o decodificacion especulativa.

## Capacidades
- Estimacion de grosor retiniano a partir de imagenes de fondo de ojo en infrarrojo cercano.
- Deteccion de edema macular diabetico (DME) en el mismo tipo de imagen.
- Inferencia mediante ensemble: promedio de 15 redes por fold.
- Seleccion de fold y semilla para validacion cruzada o despliegue con el checkpoint preferido.
- Carga directa con los scripts del repositorio de codigo (claves de checkpoint preservadas).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Cribado de retinopatia diabetica en atencion primaria: el modelo estima grosor retiniano y riesgo de DME a partir de fondo de ojo en infrarrojo cercano, una modalidad mas disponible que el OCT en consultas con equipamiento limitado.
- Triaje de pacientes en programas de telemedicina oftalmologica: las imagenes capturadas en centros remotos se procesan con el ensemble de 15 redes por fold para priorizar derivaciones a especialista.
- Investigacion clinica retrospectiva: uso de los checkpoints por fold para reproducir la validacion cruzada del articulo y comparar variantes de fuente de tokens (ebr, ebrtok, ebrtok_zs).
- Auditoria de modelos de imagen medica: la estructura de 5 folds x 3 semillas permite analizar estabilidad de predicciones y variabilidad entre semillas.
- Integracion en pipelines de analisis de imagen: los `.pt` se cargan con PyTorch y pueden insertarse en un servicio de inferencia por lotes sobre estudios almacenados.
- Validacion externa en nuevos conjuntos: el promedio de redes por fold reduce la varianza y facilita evaluar generalizacion en cohortes distintas a las de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 3,9 GB, pero el tamano de un checkpoint individual no se especifica.
- GPU recomendadas: no disponible; al ser una red de vision en PyTorch, es probable que quepa en GPUs consumer, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible (sin datos de parametros ni de memoria por checkpoint).
- Opciones de despliegue: carga con PyTorch (`torch.load`) usando los scripts del repositorio de codigo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- Modelo especializado en imagen medica oftalmologica; no es un modelo de lenguaje y no debe evaluarse con criterios de LLM.
- Licencia "other": es imprescindible revisar los terminos del repositorio antes de cualquier uso comercial o clinico.
- Uso clinico: no se documenta validacion regulatoria ni certificacion; cualquier aplicacion en diagnostico requiere evaluacion prospectiva y supervision profesional.
- Riesgo de sesgo y de generalizacion limitada a la poblacion y equipos de captura del conjunto de entrenamiento; no se detallan en la informacion disponible.
- Los pesos se distribuyen sin estados de optimizador ni scheduler; no son adecuados para reanudar entrenamiento directamente.
- El repositorio incluye 40 checkpoints; seleccionar fold y semilla incorrectos puede alterar los resultados respecto al protocolo del articulo.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/sohaibsulman/fundusthick
- Repositorio de codigo: https://github.com/Sohaibsul/fundusthick
- Descarga via CLI: `huggingface-cli download sohaibsulman/fundusthick --local-dir weights/`
